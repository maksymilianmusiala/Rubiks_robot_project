import kociemba

class NierozwiazywalnaKostkaError(Exception):
    pass

class CubeSolver:
    def __init__(self):
        pass

    def _obroc_sciane_90_cw(self, sciana: str, ile_razy: int) -> str:
        wynik = sciana
        for _ in range(ile_razy):
            
            # Indeksy po obrocie o 90 stopni zgodnie z ruchem wskazówek
            wynik = f"{wynik[6]}{wynik[3]}{wynik[0]}{wynik[7]}{wynik[4]}{wynik[1]}{wynik[8]}{wynik[5]}{wynik[2]}"
        return wynik

    def rozwiaz_kostke(self, definicja_kostki: str) -> str:

        if len(definicja_kostki) != 54:
            raise ValueError(f"Błąd wejścia: String musi mieć 54 znaki. Ma: {len(definicja_kostki)}")
            
        try:
            return kociemba.solve(definicja_kostki)
        except ValueError as e:
            raise NierozwiazywalnaKostkaError(f"Zeskanowana kostka jest niemożliwa do ułożenia: {str(e)}")

    def rozwiaz_z_auto_orientacja(self, twarze: dict) -> dict:

        wymagane_sciany = ['U', 'R', 'F', 'D', 'L', 'B']
        for sciana in wymagane_sciany:
            if sciana not in twarze:
                raise ValueError(f"Brakuje ściany '{sciana}' w przekazanym słowniku.")

        # Przeszukiwanie Brute-Force (4096 kombinacji to dla Pythona ułamek sekundy)
        for u_rot in range(4):
            for r_rot in range(4):
                for f_rot in range(4):
                    for d_rot in range(4):
                        for l_rot in range(4):
                            for b_rot in range(4):
                                
                                str_u = self._obroc_sciane_90_cw(twarze['U'], u_rot)
                                str_r = self._obroc_sciane_90_cw(twarze['R'], r_rot)
                                str_f = self._obroc_sciane_90_cw(twarze['F'], f_rot)
                                str_d = self._obroc_sciane_90_cw(twarze['D'], d_rot)
                                str_l = self._obroc_sciane_90_cw(twarze['L'], l_rot)
                                str_b = self._obroc_sciane_90_cw(twarze['B'], b_rot)
                                
                                pelny_string = str_u + str_r + str_f + str_d + str_l + str_b
                                
                                try:
                                    rozwiazanie = kociemba.solve(pelny_string)
                                    
                                    return {
                                        "ruchy": rozwiazanie,
                                        "zbudowany_string": pelny_string,
                                        "korekta_obrotow": (u_rot, r_rot, f_rot, d_rot, l_rot, b_rot)
                                    }
                                except ValueError:
                                    continue
                
        # Jeśli pętla się skończyła i nic nie znalazła:
        raise NierozwiazywalnaKostkaError(
            "Żadna orientacja nie dała poprawnej kostki. "
            "Prawdopodobnie model źle rozpoznał kolory lub zdjęcia są niepoprawne."
        )

# Globalna instancja
cube_solver = CubeSolver()