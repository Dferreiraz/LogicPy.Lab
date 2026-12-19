"""Loop principal, estados e regras do Guardião Estelar."""

from dataclasses import dataclass
from enum import Enum, auto

import pygame

import ui
from audio import Audio
from config import (
    ALTURA_TELA,
    AVISO_RECORDE_MS,
    COR_AVISO,
    COR_DANO,
    COR_DOURADA,
    COR_ESCUDO,
    COR_ESTRELA,
    COR_SUCESSO,
    DURACAO_TEXTO_MS,
    ESCUDO_COOLDOWN_MS,
    ESCUDO_DURACAO_MS,
    ESTRELAS_INICIAIS,
    FLASH_DURACAO_MS,
    FONTE_PEQUENA,
    FPS,
    FUNDO,
    INCREMENTO_VELOCIDADE,
    INTERVALO_DIFICULDADE_MS,
    INVULNERABILIDADE_MS,
    LARGURA_TELA,
    METEOROS_INICIAIS,
    METEOROS_MAX,
    PISCA_INTERVALO_MS,
    VALOR_ESTRELA,
    VALOR_ESTRELA_DOURADA,
    VELOCIDADE_ESTRELA,
    VELOCIDADE_METEORO_BASE,
    VELOCIDADE_METEORO_MAX,
    VELOCIDADE_NAVE,
    VIDAS_INICIAIS,
)
from entities import (
    Estrela,
    Meteoro,
    criar_estrela,
    criar_meteoro,
    criar_nave,
    desenhar_estrela,
    desenhar_meteoro,
    desenhar_nave,
    reposicionar_estrela,
    reposicionar_meteoro,
)
from storage import carregar_recorde, salvar_recorde


class Estado(Enum):
    """Estados possíveis da aplicação."""

    MENU = auto()
    JOGANDO = auto()
    PAUSADO = auto()
    GAME_OVER = auto()


@dataclass
class TextoFlutuante:
    """Mensagem que sobe e desaparece após alguns instantes."""

    texto: str
    x: int
    y: int
    cor: tuple[int, int, int]
    criado_em: int


class Jogo:
    """Controla o loop, os estados e as regras do Guardião Estelar."""

    def __init__(
        self,
        tela: pygame.Surface,
        relogio: pygame.time.Clock,
    ) -> None:
        """Prepara os recursos e abre o menu inicial."""
        self.tela = tela
        self.relogio = relogio
        self.audio = Audio()
        self.recorde = carregar_recorde()
        self.rodando = True
        self.estado = Estado.MENU
        self.nave = criar_nave()
        self.meteoros: list[Meteoro] = []
        self.estrelas: list[Estrela] = []
        self.textos: list[TextoFlutuante] = []
        self.pontos = 0
        self.vidas = VIDAS_INICIAIS
        self.nivel = 1
        self.inicio_partida = 0
        self.escudo_ate = 0
        self.escudo_cooldown_ate = 0
        self.invulneravel_ate = 0
        self.aviso_recorde_ate = 0
        self.aviso_recorde_mostrado = False
        self.flash_ate = 0

    def run(self) -> None:
        """Executa o loop principal até a janela ser fechada."""
        while self.rodando:
            agora = pygame.time.get_ticks()
            self._processar_eventos(agora)
            if self.estado is Estado.JOGANDO:
                self._atualizar(agora)
            self._desenhar(agora)
            pygame.display.flip()
            self.relogio.tick(FPS)

    def _processar_eventos(self, agora: int) -> None:
        """Trata teclado e fechamento da janela conforme o estado."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando = False
            elif evento.type != pygame.KEYDOWN:
                continue
            elif evento.key == pygame.K_m:
                self.audio.alternar_mute()
            elif self.estado is Estado.MENU:
                if evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                    self._nova_partida()
                elif evento.key == pygame.K_ESCAPE:
                    self.rodando = False
            elif self.estado is Estado.JOGANDO:
                if evento.key == pygame.K_p:
                    self.estado = Estado.PAUSADO
                elif evento.key == pygame.K_SPACE:
                    self._ativar_escudo(agora)
            elif self.estado is Estado.PAUSADO:
                if evento.key == pygame.K_p:
                    self.estado = Estado.JOGANDO
            elif self.estado is Estado.GAME_OVER:
                if evento.key == pygame.K_r:
                    self._nova_partida()
                elif evento.key == pygame.K_ESCAPE:
                    self.estado = Estado.MENU

    def _nova_partida(self) -> None:
        """Reinicia a partida mantendo o recorde persistido."""
        self.nave = criar_nave()
        self.meteoros = [criar_meteoro() for _ in range(METEOROS_INICIAIS)]
        self.estrelas = [criar_estrela() for _ in range(ESTRELAS_INICIAIS)]
        self.textos = []
        self.pontos = 0
        self.vidas = VIDAS_INICIAIS
        self.nivel = 1
        self.inicio_partida = pygame.time.get_ticks()
        self.escudo_ate = 0
        self.escudo_cooldown_ate = 0
        self.invulneravel_ate = 0
        self.aviso_recorde_ate = 0
        self.aviso_recorde_mostrado = False
        self.flash_ate = 0
        self.estado = Estado.JOGANDO

    def _ativar_escudo(self, agora: int) -> None:
        """Ativa o escudo se ele estiver pronto."""
        if agora < self.escudo_cooldown_ate:
            return
        self.escudo_ate = agora + ESCUDO_DURACAO_MS
        self.escudo_cooldown_ate = self.escudo_ate + ESCUDO_COOLDOWN_MS
        self.audio.tocar("escudo")

    def _escudo_status(self, agora: int) -> tuple[str, tuple[int, int, int]]:
        """Retorna o texto e a cor do status do escudo."""
        if agora < self.escudo_ate:
            restante = (self.escudo_ate - agora) // 1000 + 1
            return f"ESCUDO: {restante}s", COR_ESCUDO
        if agora < self.escudo_cooldown_ate:
            restante = (self.escudo_cooldown_ate - agora) // 1000 + 1
            return f"RECARGA: {restante}s", COR_AVISO
        return "ESCUDO: PRONTO", COR_SUCESSO

    def _velocidade_meteoro(self) -> int:
        """Calcula a velocidade dos meteoros para o nível atual."""
        velocidade = VELOCIDADE_METEORO_BASE
        velocidade += (self.nivel - 1) * INCREMENTO_VELOCIDADE
        return min(velocidade, VELOCIDADE_METEORO_MAX)

    def _atualizar(self, agora: int) -> None:
        """Atualiza movimento, dificuldade, entidades e colisões."""
        self._mover_nave()
        self._atualizar_dificuldade(agora)
        self._atualizar_meteoros(agora)
        if self.estado is not Estado.JOGANDO:
            return
        self._atualizar_estrelas(agora)
        self._atualizar_textos(agora)

    def _mover_nave(self) -> None:
        """Move a nave com as setas e mantém dentro da tela."""
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.nave.x -= VELOCIDADE_NAVE
        if teclas[pygame.K_RIGHT]:
            self.nave.x += VELOCIDADE_NAVE
        self.nave.clamp_ip(self.tela.get_rect())

    def _atualizar_dificuldade(self, agora: int) -> None:
        """Sobe o nível e adiciona meteoros conforme o tempo passa."""
        decorrido = agora - self.inicio_partida
        novo_nivel = 1 + decorrido // INTERVALO_DIFICULDADE_MS
        if novo_nivel > self.nivel:
            self.nivel = novo_nivel
            self.audio.tocar("nivel")
            self._adicionar_texto(
                f"NÍVEL {self.nivel}",
                LARGURA_TELA // 2,
                180,
                COR_SUCESSO,
                agora,
            )
        alvo = min(METEOROS_MAX, METEOROS_INICIAIS + self.nivel - 1)
        while len(self.meteoros) < alvo:
            self.meteoros.append(criar_meteoro())

    def _atualizar_meteoros(self, agora: int) -> None:
        """Move os meteoros e resolve colisões com a nave."""
        velocidade = self._velocidade_meteoro()
        for meteoro in self.meteoros:
            meteoro.rect.y += velocidade
            if meteoro.rect.top > ALTURA_TELA:
                reposicionar_meteoro(meteoro)
                continue
            if not self.nave.colliderect(meteoro.rect):
                continue
            if agora < self.escudo_ate:
                reposicionar_meteoro(meteoro)
                self.audio.tocar("escudo")
            elif agora >= self.invulneravel_ate:
                self._levar_dano(agora)
                reposicionar_meteoro(meteoro)
                if self.estado is not Estado.JOGANDO:
                    return

    def _atualizar_estrelas(self, agora: int) -> None:
        """Move as estrelas e contabiliza as coletas."""
        for estrela in self.estrelas:
            estrela.rect.y += VELOCIDADE_ESTRELA
            if self.nave.colliderect(estrela.rect):
                valor = (
                    VALOR_ESTRELA_DOURADA
                    if estrela.dourada
                    else VALOR_ESTRELA
                )
                cor = COR_DOURADA if estrela.dourada else COR_ESTRELA
                self.pontos += valor
                self.audio.tocar("dourada" if estrela.dourada else "coleta")
                self._adicionar_texto(
                    f"+{valor}",
                    estrela.rect.centerx,
                    estrela.rect.centery,
                    cor,
                    agora,
                )
                self._verificar_recorde(agora)
                reposicionar_estrela(estrela)
            elif estrela.rect.top > ALTURA_TELA:
                reposicionar_estrela(estrela)

    def _levar_dano(self, agora: int) -> None:
        """Desconta uma vida, ativa invulnerabilidade e feedback de dano."""
        self.vidas -= 1
        self.invulneravel_ate = agora + INVULNERABILIDADE_MS
        self.flash_ate = agora + FLASH_DURACAO_MS
        self.audio.tocar("dano")
        self._adicionar_texto(
            "-1 VIDA",
            self.nave.centerx,
            self.nave.top - 10,
            COR_DANO,
            agora,
        )
        if self.vidas <= 0:
            self.vidas = 0
            self._finalizar_partida()

    def _finalizar_partida(self) -> None:
        """Encerra a partida, salva o recorde e mostra o game over."""
        self.estado = Estado.GAME_OVER
        salvar_recorde(self.recorde)
        self.audio.tocar("fim")

    def _verificar_recorde(self, agora: int) -> None:
        """Atualiza o recorde e agenda o aviso único de novo recorde."""
        if self.pontos <= self.recorde:
            return
        self.recorde = self.pontos
        salvar_recorde(self.recorde)
        if not self.aviso_recorde_mostrado:
            self.aviso_recorde_mostrado = True
            self.aviso_recorde_ate = agora + AVISO_RECORDE_MS

    def _adicionar_texto(
        self,
        texto: str,
        x: int,
        y: int,
        cor: tuple[int, int, int],
        agora: int,
    ) -> None:
        """Registra um texto flutuante."""
        self.textos.append(TextoFlutuante(texto, x, y, cor, agora))

    def _atualizar_textos(self, agora: int) -> None:
        """Remove os textos flutuantes já expirados."""
        self.textos = [
            texto
            for texto in self.textos
            if agora - texto.criado_em < DURACAO_TEXTO_MS
        ]

    def _desenhar(self, agora: int) -> None:
        """Desenha o mundo, o HUD e a sobreposição do estado atual."""
        self.tela.fill(FUNDO)
        if self.estado is Estado.MENU:
            ui.desenhar_menu(self.tela, self.recorde, self.audio.mudo)
            return

        for estrela in self.estrelas:
            desenhar_estrela(self.tela, estrela)
        for meteoro in self.meteoros:
            desenhar_meteoro(self.tela, meteoro.rect)
        self._desenhar_nave(agora)

        escudo_texto, escudo_cor = self._escudo_status(agora)
        ui.desenhar_hud(
            self.tela,
            self.pontos,
            self.recorde,
            self.vidas,
            self.nivel,
            escudo_texto,
            escudo_cor,
            self.audio.mudo,
        )

        self._desenhar_textos(agora)
        self._desenhar_flash(agora)
        if agora < self.aviso_recorde_ate:
            ui.desenhar_aviso_recorde(self.tela)
        if self.estado is Estado.PAUSADO:
            ui.desenhar_pausa(self.tela)
        elif self.estado is Estado.GAME_OVER:
            ui.desenhar_game_over(self.tela, self.pontos, self.recorde)

    def _desenhar_nave(self, agora: int) -> None:
        """Desenha a nave, o escudo e a piscada de invulnerabilidade."""
        if agora < self.escudo_ate:
            pygame.draw.circle(
                self.tela,
                COR_ESCUDO,
                self.nave.center,
                42,
                3,
            )
        piscando = (
            agora < self.invulneravel_ate
            and (agora // PISCA_INTERVALO_MS) % 2 == 1
        )
        if not piscando:
            desenhar_nave(self.tela, self.nave)

    def _desenhar_textos(self, agora: int) -> None:
        """Desenha os textos flutuantes subindo."""
        for texto in self.textos:
            idade = agora - texto.criado_em
            ui.desenhar_texto(
                self.tela,
                texto.texto,
                FONTE_PEQUENA,
                texto.cor,
                centro=(texto.x, texto.y - idade // 30),
            )

    def _desenhar_flash(self, agora: int) -> None:
        """Desenha um flash vermelho rápido ao levar dano."""
        if agora >= self.flash_ate:
            return
        restante = (self.flash_ate - agora) / FLASH_DURACAO_MS
        flash = pygame.Surface((LARGURA_TELA, ALTURA_TELA))
        flash.fill(COR_DANO)
        flash.set_alpha(int(120 * max(0.0, restante)))
        self.tela.blit(flash, (0, 0))
