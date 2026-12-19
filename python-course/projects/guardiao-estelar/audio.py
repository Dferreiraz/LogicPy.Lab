"""Sons sintetizados com fallback silencioso e controle de mute."""

import array
import math

import pygame

TAXA_AMOSTRAGEM = 44100


class Audio:
    """Gerencia os efeitos sonoros do jogo."""

    def __init__(self) -> None:
        """Inicializa o mixer e sintetiza os sons disponíveis."""
        self.mudo = False
        self.ativo = self._iniciar_mixer()
        self.sons: dict[str, pygame.mixer.Sound] = {}
        if self.ativo:
            self._criar_sons()

    def _iniciar_mixer(self) -> bool:
        """Tenta inicializar o mixer; retorna False se não houver áudio."""
        try:
            if pygame.mixer.get_init() is None:
                pygame.mixer.init(
                    frequency=TAXA_AMOSTRAGEM,
                    size=-16,
                    channels=1,
                    buffer=512,
                )
            return pygame.mixer.get_init() is not None
        except pygame.error:
            return False

    def _tom(
        self,
        frequencia: float,
        duracao_ms: int,
        volume: float,
    ) -> pygame.mixer.Sound | None:
        """Sintetiza um tom senoidal com envelope de fade."""
        mixer = pygame.mixer.get_init()
        if mixer is None:
            return None

        taxa = mixer[0]
        total = int(taxa * duracao_ms / 1000)
        amostras = array.array("h")
        for i in range(total):
            envelope = min(1.0, i / 200, (total - i) / 200)
            onda = math.sin(2.0 * math.pi * frequencia * i / taxa)
            amostras.append(int(onda * envelope * volume * 32767))

        try:
            return pygame.mixer.Sound(buffer=amostras.tobytes())
        except pygame.error:
            return None

    def _criar_sons(self) -> None:
        """Gera os efeitos usados pelo jogo."""
        candidatos = {
            "coleta": self._tom(660.0, 90, 0.20),
            "dourada": self._tom(990.0, 150, 0.25),
            "dano": self._tom(140.0, 240, 0.30),
            "escudo": self._tom(440.0, 180, 0.20),
            "nivel": self._tom(550.0, 120, 0.18),
            "fim": self._tom(110.0, 500, 0.28),
        }
        self.sons = {
            nome: som for nome, som in candidatos.items() if som is not None
        }

    def tocar(self, nome: str) -> None:
        """Toca um efeito pelo nome, respeitando o mute."""
        if self.mudo:
            return
        som = self.sons.get(nome)
        if som is not None:
            som.play()

    def alternar_mute(self) -> bool:
        """Alterna o mute e retorna o novo estado."""
        self.mudo = not self.mudo
        return self.mudo
