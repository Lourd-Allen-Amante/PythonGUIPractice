import io
import requests
import pygame


class AudioPlayer:
    def __init__(self):
        self.ready = False
        self.current_url = None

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
            return True
        except (requests.RequestException, pygame.error) as e:
            print("Play failed: ", e)
            self.current_url = None
            return False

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
