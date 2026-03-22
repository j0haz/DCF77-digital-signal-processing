import numpy as np
import matplotlib.pyplot as plt
from librosa import stft
from scipy.signal import find_peaks, medfilt


A_carrier = 1337e4
F_carrier = 77.5e3 # Hz
F_sample = 4000 # Hz

sec_to_samples = lambda s: int(s * F_sample) # helper func, seconds to samples

def T_coef(m, H, Fs):  # in s, index to second
    return (m*H)/Fs

def F_coef(k, N, Fs):  # in Hz, index to freq
    return (k*Fs)/N

def F_coef_inv(f, N, Fs):  # freq to index 
    return int(f * N / Fs)


def modulate(bit_string: str, plot: bool = True) -> np.ndarray:

    print("[*] modulate:", bit_string)

    assert len(bit_string.replace("0", "").replace("1", "")) == 0 # only bit strings allowed

    n_bit_string = len(bit_string)

    time = np.linspace(0, n_bit_string, sec_to_samples(n_bit_string)) # sample timeline

    carrier_signal = A_carrier * np.sin(2.0 * np.pi * F_carrier * time) # creates sin signal with A_carrier amplitude and frequency F_carrier_Hz

    A = np.ones_like(carrier_signal) # create Amplitude array with same length like signal but all ones

    for i in range(n_bit_string): # foreach bit in bitstring ...

        bit = bit_string[i]
        
        time_i = sec_to_samples(i)
        
        dur_i = sec_to_samples(0.1 if bit == "0" else 0.2)

        A[time_i:time_i + dur_i] = 0.15 # lower amplitude

    modulated_signal = A * carrier_signal # multiply for final signal

    # plot ?
    if plot:
        fig = plt.figure()

        ax1 = fig.add_subplot(3, 1, 1)
        ax2 = fig.add_subplot(3, 1, 2)
        ax3 = fig.add_subplot(3, 1, 3)

        ax1.plot(time, carrier_signal)
        ax2.plot(time, A)
        ax3.plot(time, modulated_signal)

        ax1.set_title("Carrier Signal 77.5 kHz")
        ax2.set_title("Amplitude")
        ax3.set_title("Modulated signal")

        ax3.set_xlabel("time in s")

        plt.tight_layout()

        plt.show()

    return modulated_signal


def demodulate_timeDomain(x: np.ndarray, plot=True):

    print("[*] demodulate time domain")

    x = np.abs(x) / np.max(x) # [0, 1]

    amplitude = np.ones_like(x)
    amplitude[x < 0.5] = 0

    ksize = int(0.05 * F_sample) # 50ms kernel size
    ksize += 1 if ksize % 2 == 0 else 0
    amplitude = medfilt(amplitude, kernel_size=ksize) # median filter

    bits = ""
    dur_m = 0

    for i in range(len(amplitude)):
        if amplitude[i] == 0:
            dur_m += 1
        else:
            if dur_m != 0:
                t = dur_m / F_sample # seconds
                bits += "1" if t > 0.15 else "0"
                dur_m = 0

    if plot:
        fig = plt.figure()
        ax1 = fig.add_subplot(1, 1, 1)
        ax1.plot(amplitude)
        plt.show()

    return bits


def demodulate_freqDomain(x: np.ndarray, plot: bool = True):

    print("[*] demodulate freq domain")

    Fs = F_sample

    # compute alias freq
    n = int(round(F_carrier / float(F_sample))) 
    F_alias = np.abs(F_carrier - n * F_sample)

    t_res = 0.025 # STFT with 25ms resolution
    f_res = 50 # STFT with 50Hz resolution
    
    H = int(t_res * Fs)  # t_res s hop length
    N = int(Fs / f_res)  # f_res Hz resolution
    x_dur = x.shape[0] / Fs  # duration of x

    # compute STFT
    X = stft(x, n_fft=N, hop_length=H, window="hann", pad_mode='constant', center=False)
    Y = np.abs(X) ** 2

    # derive measures
    k = np.arange(len(X))
    m = np.arange(len(X[0]))
    t = T_coef(m, H, Fs)
    f = F_coef(k, N, Fs)

    print(f"F_alias = {F_alias}, n = {n}")
    k_alias = F_coef_inv(F_alias, N, Fs)

    # print resolution details, desired ones compared with output
    print("tres:", T_coef(1, H, Fs), "desired:", t_res, "H:", H, "out:", Y.shape[1])
    print("fres:", F_coef(1, N, Fs), "desired:", f_res, "N:", N, "out:", Y.shape[0])

    # norm
    Y /= Y.max()
    Y[Y < 0.5] = 0
    Y[Y >= 0.5] = 1

    # plot ?
    if plot:
        fig = plt.figure()
        left = t[0]
        right = t[-1]

        ax = fig.add_subplot(1, 1, 1)
        ax.set_ylabel('freq in Hz')
        ax.set_xlabel('time in s')
        im = ax.imshow(Y, origin='lower', aspect='auto', cmap="gray_r",
                        extent=[left, right, f[0], f[-1]])
        plt.colorbar(im)

        ax.set_title(f"STFT of the received signal, F_alias = {F_alias} Hz")

        plt.show()


    # interprete

    signal = Y[k_alias, :]

    bits = ""
    dur_m = 0

    for i in range(len(signal)):
        if signal[i] == 0:
            dur_m += 1
        else:
            if dur_m != 0:
                t = T_coef(dur_m, H, Fs)
                bits += "1" if t > 0.15 else "0"
                dur_m = 0

    return bits
    