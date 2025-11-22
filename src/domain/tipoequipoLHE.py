class TipoEquipoLHE:
    SISTEMA = "1"
    ESLINGA = "2"

    COMPONENTE_CADENA = "1"
    COMPONENTE_CABLE = "2"
    COMPONENTE_POLIESTER_PLANO = "3"
    COMPONENTE_POLIESTER_REDONDO = "4"

    def __init__(self):
        self._default_desc = "Equipo genérico"

    @property
    def default_desc(self):
        return self._default_desc
    
    
    class TipoEquipoLHE:
        SISTEMA = "1"
        ESLINGA = "2"

        COMPONENTE_CADENA = "1"
        COMPONENTE_CABLE = "2"
        COMPONENTE_POLIESTER_PLANO = "3"
        COMPONENTE_POLIESTER_REDONDO = "4"

        def __init__(self):
            self._default_desc = "Equipo genérico"

        @property
        def default_desc(self):
            return self._default_desc


    # Instantiate and use at module level (outside the class body)
    equipo = TipoEquipoLHE()
    print(f"Descripción por defecto: {equipo.default_desc}")
    print(f"Sistema: {TipoEquipoLHE.SISTEMA}")
    print(f"Componente de cinta: {TipoEquipoLHE.COMPONENTE_CADENA}")
    print(f"Descripción por defecto: {equipo.default_desc}")
    print(f"Sistema: {TipoEquipoLHE.SISTEMA}")
    print(f"Componente de cinta: {TipoEquipoLHE.COMPONENTE_CADENA}")