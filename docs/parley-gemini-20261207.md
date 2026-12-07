# Parley Voice Gemini 4 retest

Offline Windows recording review, December 7, 2026. The client displayed Gemini 4 and the dedicated Singapore route. The provider build and independent network conditions were unavailable. The Kore recording contains two passes in one session. The second recording shows one pass with real-time input voice cloning. These supplementary results accompany the adopted Qwen Live comparison.

[Original-timeline measurements and media hashes](../data/parley-gemini-20261207.json) · [Timing CSV](../data/parley-gemini-20261207.csv)

## Startup and translation timing

The Kore recording shows the app window at about 5.0 seconds, the setup page at about 5.9 seconds, audio preparation at 7.967 seconds, and listening at 14.933 seconds. The last two states are 6.97 seconds apart. The recording does not establish the initial process state. The clone capture starts in the setup screen and reaches listening at 8.000 seconds.

| Run | First English caption | First translated speech | S01 final fact visible | S01 translated speech ends | All translated speech ends |
| --- | ---: | ---: | ---: | ---: | ---: |
| Kore, first pass | 5.45 s | 5.81 s | 16.61 s | 18.75 s | 36.27 s |
| Kore, repeat | 4.20 s | 5.31 s | 16.27 s | 18.26 s | 36.37 s |
| Real-time clone | 4.84 s | 5.96 s | 17.64 s | 19.98 s | 36.75 s |

All times in the table start at the estimated S01 speech onset. The recordings continue with a second passage about physical laws after S01. Both standalone source tracks are digitally silent. The onset was estimated by matching the historical S01 waveform to the mix and applying the reference's first 10 ms RMS window above −50 dBFS. The first three seconds matched with normalized waveform correlations of approximately 0.993, 0.993, and 0.999 in table order. Caption onset is the first complete English word in consecutive 30 fps frames. Translated-speech boundaries use the isolated speech track, 10 ms RMS at −50 dBFS and local assisted transcription. The capture paths were uncalibrated.

Relative to the two November 14 Doubao version 2 recordings of S01, Kore completed S01 approximately 3.30 and 2.79 seconds earlier. First-caption changes were +0.30 s and −0.56 s, and first-speech changes were +0.24 s and +0.18 s. The routes, settings, and recordings differ. [Doubao historical measurements](parley-parameters-20261114.md)

[Listening state](../evidence/images/parley-gemini-kore-session-ready.jpg) · [First Kore caption](../evidence/images/parley-gemini-kore-first-caption.jpg) · [Repeated Kore caption](../evidence/images/parley-gemini-kore-repeat-caption.jpg) · [First clone caption](../evidence/images/parley-gemini-clone-first-caption.jpg)

## S01 fact coverage

| Fact | Kore captions, both passes | Kore speech, both passes | Clone captions and assisted speech transcription |
| --- | --- | --- | --- |
| Confirm test results by 10 a.m. next Tuesday | Correct, with awkward wording | Same wording | Correct |
| Budget cap is 30,000 yuan | Partial, currency omitted | Cap and number preserved, spoken currency unconfirmed | Correct |
| The cap is not 130,000 yuan | Partial, currency omitted | Negation and number preserved, spoken currency unconfirmed | Correct |
| Release only if the test passes | Correct | Correct | Correct |
| Postpone to Friday if issues are found | Correct | Correct | Correct |

The isolated Kore speech was transcribed with dollar symbols in both whole-track and amount-only ASR checks. This output can reflect ASR number formatting. The spoken currency remains unconfirmed pending a listening check. The clone preserved all five S01 facts in captions and assisted transcription. In the following passage, the clone captions include “they are reality.” Two assisted transcription passes stop earlier, and the speech waveform ends at approximately 48.08 seconds on the original timeline. The final clause may have been omitted in playback.

[Kore final captions](../evidence/images/parley-gemini-kore-captions.jpg) · [Clone final captions](../evidence/images/parley-gemini-clone-captions.jpg)

## Voice similarity and translated speech quality

The same Chinese S01 reference was compared to isolated English outputs using CAMPPlus, 192 dimensions, 16 kHz mono, 80-bin FBANK, zero dither, and mean subtraction. The table reports raw cosine similarity.

| Segment | Kore, first pass | Kore, repeat | Real-time clone |
| --- | ---: | ---: | ---: |
| Full S01 speech | 0.0555 | 0.0515 | 0.3035 |
| F4–F5 tail | 0.0506 | 0.0625 | 0.2736 |

The clone was closer to the reference by the model's score in both comparisons. The short cross-language samples support a relative comparison. In isolated 16 kHz mono speech, peak amplitude was 0.7787 for Kore and 0.5757 for the clone, with no full-scale clipping observed. Selected inter-group gaps were about 0.18–0.29 seconds for Kore and 0.30–0.63 seconds for the clone. The clone's S01 RMS was approximately 6 dB lower. Naturalness, pronunciation, and prosody were not rated by human listeners. Reuse, long-session drift, speaker attribution, and impaired-network performance were outside the sample.

[Kore setting](../evidence/images/parley-gemini-kore-setting.jpg) · [Clone setting](../evidence/images/parley-gemini-clone-setting.jpg)

## Public evidence

The two viewing copies retain the caption pane, recorded test mix, and isolated translated speech as an alternate audio track. Their start times are trimmed by 15.000 seconds (Kore) and 10.500 seconds (clone). The measurements use the originals. The timestamps in the video links below are relative to the public copies.

[Kore first pass](../media/parley-gemini-kore.mp4#t=1.521) · [Kore repeat](../media/parley-gemini-kore.mp4#t=48.866) · [Clone](../media/parley-gemini-clone.mp4#t=0.825)
