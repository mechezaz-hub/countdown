for index in range(91):
    music.play(music.tone_playable(311, music.beat(BeatFraction.BREVE)),
        music.PlaybackMode.IN_BACKGROUND)
    basic.show_number(80 - index)
music.play(music.tone_playable(392, music.beat(BeatFraction.BREVE)),
    music.PlaybackMode.IN_BACKGROUND)
basic.show_string("GO!")