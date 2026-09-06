// Mapowanie standardowych kolorów kostki Rubika
export const CUBE_COLORS = {
    U: '#FFFFFF', 
    R: '#B71234', 
    F: '#009E60', 
    D: '#FFD500', 
    L: '#FF5800', 
    B: '#0046AD', 
    EMPTY: '#333333'
};

/**
 * Zwraca kolor HEX dla podanej litery.
 */
export const getColorForLetter = (letter) => {
    return CUBE_COLORS[letter] || CUBE_COLORS.EMPTY;
};