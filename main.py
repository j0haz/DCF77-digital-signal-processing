import numpy as np
from dcf77 import F_sample, modulate, demodulate_timeDomain, demodulate_freqDomain

if __name__ == "__main__":
    

    #
    # MODULATE
    #

    bit_string = "110100100"

    modulated_signal = modulate(bit_string, plot=True)

    np.save(f"./signals/dcf77_{F_sample}Hz_samplerate.npy", modulated_signal)


    #
    # DEMODULATE: both, time domain and freq domain
    #

    modulated_signal = np.load(f"./signals/dcf77_{F_sample}Hz_samplerate.npy") 

    bits = demodulate_timeDomain(modulated_signal)

    print("Result:", bits)

    
    modulated_signal = np.load(f"./signals/dcf77_{F_sample}Hz_samplerate.npy") 

    bits = demodulate_freqDomain(modulated_signal, plot=True)

    print("Result:", bits)
