import io
import requests
import pygame


class AudioPlayer:
    def __init__(self):
        self.ready = False
        self.current_url = None
        self.start_offset = 0

        try:
            pygame.mixer.init()
            self.ready = True
        except pygame.error as e:
            print("Audio init failed: ", e)

    def play(self, url):
        if not self.ready or not url:
            return False

        try:
            response = requests.get(url, timeout = 20)
            response.raise_for_status()

            audio_data = io.BytesIO(response.content)
            pygame.mixer.music.load(audio_data, "mp3")
            pygame.mixer.music.play()

            self.current_url = url
            self.start_offset = 0
            return True

        except (requests.RequestException, pygame.error) as e:
            print("Play failed: ", e)
            self.current_url = None
            return False
    def get_position(self):
        if not self.ready:
            return 0

        ms = pygame.mixer.music.get_pos()
        if ms < 0:
            return 0
        return self.start_offset + ms / 1000

    def seek(self, seconds):
        if not self.ready or self.current_url is None:
            return False

        try:
            pygame.mixer.music.play(start = seconds)
            self.start_offset = seconds
            return True
        except pygame.error as e:
            print("seek failed: ", e)
            return False

    def is_busy(self):
        if not self.ready:
            return False
        return pygame.mixer.music.get_busy()

    def pause(self):
        if self.ready:
            pygame.mixer.music.pause()

    def resume(self):
        if self.ready:
            pygame.mixer.music.unpause()

    def stop(self):
        if self.ready:
            pygame.mixer.music.stop()
        self.current_url = None
