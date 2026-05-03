for (let index = 0; index <= 90; index++) {
    music.play(music.tonePlayable(311, music.beat(BeatFraction.Breve)), music.PlaybackMode.InBackground)
    basic.showNumber(80 - index)
}
music.play(music.tonePlayable(392, music.beat(BeatFraction.Breve)), music.PlaybackMode.InBackground)
basic.showString("GO!")
