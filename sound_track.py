from pygame import *
import sounddevice as sd
import scipy.io.wavfile as wav
display.set_caption("Sound_mod")

fs = 44100


recording = None
is_recording = False
voice_file = "voice_record.wav"
minus_track = "MinusDuHast.mp3"


chunk = 1024
window_size = 1200,600

init()
mixer.init()
mixer_music.set_volume(0.5)
WIN = display.set_mode((window_size))
clock = time.Clock()
display.set_caption("Live Audio mic")

font.init()
font_big = font.SysFont("Arial", 32)
btn_rect = Rect(425, 250, 350, 80)

rect_color = "white"
btn_text = "Запис"

def start_voice_recording():
    global recording
    recording = sd.rec(int(fs * 5), samplerate=fs, channels=2, dtype="int16" )
    print("🎤 Запис стартував")

def stop_voice_recording():
    global recording
    sd.stop()
    sd.wait()
    if recording is not None:
        wav.write(voice_file, fs, recording)

def play_song_and_voice_together():
    mixer_music.load(minus_track)
    mixer_music.play()
    voice_sound = mixer.Sound(voice_file)
    voice_sound.play()

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()
        if e.type == MOUSEBUTTONDOWN:
            if btn_rect.collidepoint(e.pos):
                if not is_recording:
                    rect_color = 'red'
                    btn_text = 'Стоп та прослухати'
                    is_recording = True
                    mixer.music.load(minus_track)
                    mixer.music.play()
                else:
                    rect_color = 'white'
                    btn_text = 'Запис'
                    is_recording = False
                    stop_voice_recording()
                    play_song_and_voice_together()

    WIN.fill('grey')
    draw.rect(WIN, rect_color, btn_rect)
    text_surface = font_big.render(btn_text, True, 'black')
    WIN.blit(text_surface, (btn_rect.x + 20, btn_rect.y + 25))

    display.update()
    clock.tick(30)