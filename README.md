##  Context
### DCF77 Signal: Context for Digital Signal Processing
The DCF77 signal is a longwave time signal broadcast by the DCF77 radio station in Mainflingen, Germany. Operated by the Physikalisch-Technische Bundesanstalt (PTB), it serves as the official time standard for Germany and much of Europe. The signal transmits at a frequency of 77.5 kHz and encodes time information using amplitude shift keying (ASK) modulation.
### Key Features:
- Modulation: DCF77 uses ASK (Amplitude Shift Keying) to encode time data. The carrier amplitude is reduced by 15–17 dB for 0.1 or 0.2 seconds to represent binary 0 or 1, respectively.
- Demodulation: To decode the signal, a receiver must detect these amplitude changes and interpret the binary pulses according to the DCF77 protocol.
- Applications: Widely used in radio-controlled clocks, synchronization systems, and as a reference for digital signal processing (DSP) projects involving time signal analysis.

[more info](https://en.wikipedia.org/wiki/DCF77)

## Modulated Signal
Example bit string "110100100" modulated. Note and compare the time gaps between the "blocks". \
<img src="plots/modulation.png" width="600">

## Short-time Fourier Transform of modulated signal
Example bit string "110100100" modulated. Note and compare the time gaps between the "blocks". \
<img src="plots/demodulation.png" width="600">

## Install
```
python3 -m venv venv                            # create virtual env
source venv/bin/activate                        # activate virtual env
which python3                                   # check use of virtual env
python3 -m pip install -r requirements.txt      # install libraries
```
## Run Example
Modulates and demodulates example bitstringex:\
`source venv/bin/activate && python3 main.py`

