"""Los 100 aspectos de la escena «ambiente». El número es el del estilo en el catálogo de LumReels en el que se inspira.

Cada línea: número: (nombre, fondo, tarjeta, letra, entrada, (cielo_arriba, cielo_abajo, color_tarjeta, color_texto, color_acento))
"""
P, S, M = "palo", "serif", "mono"

CATALOGO = {
    "001": ("Agujero negro", "anillos", "neon", P, "golpe", ("#12061F", "#000000", "#1B1026", "#FFE7C2", "#FF9A2E")),
    "002": ("Bajo el océano", "burbujas", "cristal", P, "brota", ("#1FA8B8", "#042A45", "#E6FBFF", "#06303F", "#8EF3E6")),
    "003": ("Dibujos de sofá", "diagonales", "comic", P, "gira", ("#7B5CD6", "#3B2475", "#FFF6E3", "#1C1530", "#FFB938")),
    "005": ("Zoom al universo", "estrellas", "pastilla", P, "brota", ("#2A3F8F", "#070B22", "#F5F7FF", "#141C45", "#FFC857")),
    "006": ("Mapa antiguo", "calles", "marco", S, "voltea", ("#E8D4A8", "#C9AC74", "#F8ECCB", "#3E2B10", "#9E2B1E")),
    "008": ("Clase pastel", "burbujas", "pastilla", P, "cae", ("#FFD9EC", "#C9C4FF", "#FFFFFF", "#4A2C66", "#FF7EB6")),
    "011": ("Recortes de papel", "renglones", "recorte", P, "cae", ("#FBF7EA", "#EFE8D2", "#24356B", "#FFF8E1", "#F4B942")),
    "012": ("Tinta china", "montanas", "banda", S, "desliza", ("#F3EEDF", "#D9D1BC", "#FFFDF4", "#191713", "#2B2B2B")),
    "014": ("Ciudad de noche", "ciudad", "cristal", P, "desliza", ("#1B2250", "#060813", "#F2F4FF", "#12163A", "#FF9D3C")),
    "015": ("En obras", "diagonales", "comic", P, "cae", ("#8FD3FF", "#DDF2FF", "#FFD23F", "#1D1A10", "#1D1A10")),
    "016": ("Juguete brillante", "burbujas", "cristal", P, "cae", ("#FF8FB1", "#FF5C8A", "#FFFFFF", "#7A1140", "#FFE1EC")),
    "017": ("Superhéroes", "rayos", "comic", P, "golpe", ("#5FD0E8", "#E86FA8", "#FFF8DC", "#141414", "#FFD400")),
    "018": ("Mármol rosa", "marmol", "marco", S, "brota", ("#F7DCD9", "#E8BDB8", "#FFF8F5", "#4A2A2C", "#B8893B")),
    "019": ("Neón de gimnasio", "ladrillos", "neon", P, "golpe", ("#1A1020", "#0A0710", "#150E22", "#E9FFFC", "#2EF2D0")),
    "020": ("Mesa de café", "tablas", "pastilla", S, "desliza", ("#6B4226", "#3E2414", "#FFF2DF", "#3A210F", "#E3A857")),
    "021": ("Casa que brota", "colinas", "arco", P, "brota", ("#FFE8B8", "#FFC98A", "#FFFDF5", "#2F4A1E", "#4E9A3F")),
    "022": ("Cinta VHS", "escaner", "relieve", M, "golpe", ("#0E1A14", "#02060A", "#101A18", "#E8FFE8", "#6CFF8A")),
    "023": ("Vasija griega", "anillos", "marco", S, "gira", ("#2A130A", "#120603", "#D9783B", "#1C0D05", "#E8A15C")),
    "024": ("Pintura rupestre", "manchas", "recorte", S, "voltea", ("#6A4228", "#241308", "#E9C99A", "#3B1D0C", "#C8502A")),
    "025": ("La gran ola", "olas", "marco", S, "desliza", ("#F2E6C9", "#A9C6D6", "#FFF9E8", "#10274A", "#1D4E89")),
    "026": ("Fieltro cosido", "colinas", "sello", P, "brota", ("#F6A77B", "#6B5B95", "#FFF3E2", "#4A2F45", "#D94F4F")),
    "027": ("Relojería", "anillos", "cristal", S, "gira", ("#2A2F38", "#07090C", "#E9EDF3", "#14181F", "#C9A961")),
    "028": ("Manuscrito medieval", "papel", "marco", S, "voltea", ("#EBDDB5", "#D3BC86", "#FBF1D3", "#35210C", "#1E3F8F")),
    "029": ("Cine mudo", "cortinas", "marco", S, "golpe", ("#3A3A3A", "#060606", "#E8E4DA", "#111111", "#B9B2A2")),
    "030": ("Arena de colores", "olas", "pastilla", P, "cae", ("#FFE3F1", "#BDE8FF", "#FFFFFF", "#43306B", "#FF8FA3")),
    "031": ("Azulejo", "mosaico", "marco", S, "voltea", ("#F7FAFF", "#DCE8FA", "#FFFFFF", "#10337A", "#1E56B8")),
    "032": ("Teatro de sombras", "cortinas", "recorte", S, "desliza", ("#F2A93B", "#A85410", "#14100A", "#FFE3AE", "#14100A")),
    "033": ("Póster de viaje", "rayos", "banda", P, "desliza", ("#7FD1C6", "#F6E3B4", "#FFF6DD", "#12453F", "#E4572E")),
    "034": ("Plastilina", "colinas", "pastilla", P, "cae", ("#A9DEF9", "#FCE9B8", "#FFF8EE", "#5A3A1E", "#F07A4A")),
    "035": ("Noche de lluvia", "lluvia", "cristal", P, "brota", ("#1D2B45", "#070B14", "#FFE9B0", "#2A1C04", "#FFC857")),
    "037": ("Globo aerostático", "colinas", "papel", P, "brota", ("#9AD9F5", "#F9F0C8", "#FFFFFF", "#23405A", "#E5603B")),
    "038": ("Vidriera", "mosaico", "pixel", P, "gira", ("#1B1048", "#0A0620", "#FFF3C4", "#231250", "#E83E8C")),
    "039": ("Tráiler de acción", "rayos", "recorte", P, "golpe", ("#3A0D02", "#000000", "#FFFFFF", "#120501", "#FF6A00")),
    "040": ("Grabado en negro", "trama", "comic", P, "golpe", ("#17130E", "#000000", "#F1E6CF", "#17130E", "#C9302C")),
    "041": ("Maqueta nocturna", "ciudad", "arco", P, "brota", ("#33245C", "#120B24", "#FFF4DC", "#33203F", "#FF7B54")),
    "043": ("Cámara térmica", "manchas", "relieve", M, "golpe", ("#4B0C6B", "#0C0220", "#FFD43B", "#1A0430", "#FF4F1F")),
    "044": ("Libro desplegable", "tablas", "papel", S, "voltea", ("#8A5A32", "#4A2B14", "#FBF3E0", "#3B2412", "#2F8F83")),
    "045": ("Manga", "trama", "comic", P, "golpe", ("#FFFFFF", "#D8D8D8", "#FFFFFF", "#0A0A0A", "#0A0A0A")),
    "046": ("Acuarela", "manchas", "recorte", S, "brota", ("#FBF8F1", "#E6F1F4", "#FFFFFF", "#2B4A5E", "#4FA3C7")),
    "047": ("Origami", "diagonales", "recorte", P, "voltea", ("#4A3320", "#20140A", "#F3EAD7", "#26401F", "#7BB661")),
    "050": ("Globos de fiesta", "confeti", "pastilla", P, "cae", ("#FFD6E7", "#FFC2D9", "#FFFFFF", "#6A1B47", "#57C785")),
    "051": ("Art déco", "rayos", "marco", S, "brota", ("#0F1512", "#000000", "#12342A", "#F4E3AE", "#D4AF37")),
    "052": ("Dibujos de 1930", "rayos", "comic", S, "gira", ("#E9DCC0", "#BFA982", "#FBF3DF", "#241A0C", "#241A0C")),
    "053": ("Comida de anime", "confeti", "arco", P, "brota", ("#7A2E0E", "#2B0D02", "#FFF1D0", "#5A2306", "#FFB52E")),
    "054": ("Lámina botánica", "hojas", "marco", S, "brota", ("#F4EEDC", "#E3D9BC", "#FFFBEF", "#33421F", "#7A8F4B")),
    "055": ("Caramelo", "confeti", "cristal", P, "cae", ("#F7B2E0", "#A98BF0", "#FFFFFF", "#552A7A", "#FF5FB0")),
    "057": ("Ceras de niño", "papel", "sello", P, "gira", ("#FFFDF6", "#F4EFDD", "#FFE96B", "#23336B", "#E5483A")),
    "058": ("Fruta de cristal", "anillos", "cristal", P, "brota", ("#23140B", "#080402", "#E8FFF4", "#103A2A", "#FF8A4C")),
    "059": ("Colina de anime", "colinas", "banda", S, "desliza", ("#79C6F2", "#CFF0D0", "#FFFFFF", "#1E4A38", "#E4545E")),
    "060": ("Cuarto de noche", "estrellas", "arco", P, "brota", ("#27306B", "#0A0D24", "#FFF2C9", "#1E2250", "#FFD45C")),
    "061": ("Cielo 2000", "burbujas", "cristal", P, "brota", ("#2FA8F0", "#A8F0B0", "#F5FFFF", "#04486B", "#7CE04A")),
    "062": ("Risografía", "trama", "banda", P, "desliza", ("#F6EEDA", "#EFE1C0", "#FFF9EA", "#1F3FA6", "#F2542D")),
    "063": ("Bola de cristal", "cortinas", "neon", S, "gira", ("#3D1457", "#13041F", "#2A0E40", "#F6E9FF", "#C77DFF")),
    "064": ("Circo", "rayos", "marco", P, "cae", ("#F6C445", "#E8892B", "#FFF4D8", "#1B2554", "#C62E2E")),
    "065": ("Lana tejida", "mosaico", "sello", P, "brota", ("#3E8E6E", "#215943", "#FFF4E0", "#4A2338", "#F2A03D")),
    "066": ("Cristal helado", "nieve", "cristal", S, "brota", ("#163A66", "#050E22", "#EAF6FF", "#0E2D55", "#9FD8FF")),
    "067": ("Gominolas", "burbujas", "pastilla", P, "cae", ("#8E5BD9", "#E86AB5", "#FFF3FA", "#5B1A63", "#FFD23F")),
    "069": ("Desierto de nácar", "montanas", "cristal", S, "brota", ("#E9B7F0", "#9AD9F5", "#FFFFFF", "#3A2465", "#B46CE0")),
    "070": ("Ciudad de juguete", "ciudad", "pastilla", P, "cae", ("#86D3FF", "#FFE0B5", "#FFFFFF", "#27406B", "#FFB400")),
    "071": ("Gran ópera", "cortinas", "marco", S, "voltea", ("#4D0A12", "#140204", "#F7E7BE", "#3A0A0A", "#D4AF37")),
    "072": ("Cartero caracol", "hojas", "papel", P, "desliza", ("#BDE7A8", "#7FBF6B", "#FFFDF2", "#2E4A1C", "#D8453A")),
    "073": ("Ala de mariposa", "escaner", "neon", S, "brota", ("#0B1F5C", "#05092A", "#0E1C55", "#E4F0FF", "#5AA9FF")),
    "074": ("Salón de lujo", "damero", "marco", S, "voltea", ("#5C1218", "#1E0406", "#F3E5C8", "#3C0C10", "#C79A4B")),
    "075": ("Televisión de 1970", "damero", "arco", S, "desliza", ("#E8892B", "#B85A12", "#FFF1CF", "#4A2406", "#6B7A1E")),
    "076": ("Boceto a lápiz", "renglones", "sello", S, "voltea", ("#FDFCF7", "#EDEAE0", "#FFFFFF", "#2D2D2D", "#6B6B6B")),
    "077": ("Garabatos a boli", "papel", "comic", S, "gira", ("#FFFFFF", "#EEF2FB", "#FFFFFF", "#1A2C8F", "#3556D4")),
    "078": ("Tela índigo", "manchas", "sello", P, "brota", ("#16337A", "#071238", "#EAF0FF", "#10245C", "#8FB4FF")),
    "079": ("Farolillos", "olas", "arco", S, "brota", ("#241A5E", "#0C0826", "#FFE9B5", "#3A1608", "#FF6B4A")),
    "081": ("Oro en las grietas", "marmol", "banda", S, "desliza", ("#241C17", "#0A0705", "#F1E7D6", "#2B1E10", "#E0B54A")),
    "083": ("Pintura al agua", "marmol", "cristal", S, "gira", ("#0F6E7A", "#06303A", "#FFF8F0", "#0A3A42", "#FF8A5C")),
    "084": ("Muro egipcio", "ladrillos", "marco", S, "voltea", ("#D2A75E", "#94672A", "#F6E4B8", "#33200A", "#1F6E6A")),
    "087": ("Rótulo pintado", "ladrillos", "arco", S, "cae", ("#7A3A28", "#3B170E", "#14110D", "#FFE29A", "#D9A520")),
    "088": ("Futurismo", "diagonales", "banda", P, "golpe", ("#E0492E", "#8E1E12", "#F7EFDC", "#161616", "#161616")),
    "089": ("Impresionismo", "manchas", "papel", S, "brota", ("#8EB8E0", "#C9DDA8", "#FFFAEC", "#24406A", "#F2A65A")),
    "090": ("Cartel fluorescente", "trama", "neon", P, "golpe", ("#141414", "#000000", "#101010", "#FDFF6B", "#FF2EC4")),
    "092": ("Cianotipo", "olas", "marco", S, "brota", ("#1B4A8A", "#0A2149", "#F2F7FF", "#0F2E63", "#BFD8FF")),
    "093": ("Piezas de construcción", "damero", "relieve", P, "cae", ("#4CAF50", "#2E7D32", "#FFD600", "#1A1A1A", "#E53935")),
    "095": ("Revista de 1950", "rayos", "recorte", P, "golpe", ("#F0C34E", "#C94B2C", "#FFF3D6", "#2A0F08", "#2A0F08")),
    "096": ("Oro fundido", "confeti", "banda", S, "brota", ("#3A1E05", "#100700", "#FFE7A8", "#3A2200", "#FFB000")),
    "099": ("Placa de circuito", "circuito", "neon", M, "golpe", ("#0A3B26", "#02160D", "#06281A", "#E6FFF0", "#FF9E2C")),
    "100": ("Escáner láser", "escaner", "neon", M, "desliza", ("#04141C", "#000406", "#05202B", "#E0FBFF", "#35E0FF")),
    "103": ("Trazos de luz", "hilos", "cristal", P, "gira", ("#1D0F45", "#05030F", "#F2ECFF", "#241150", "#FF5FD2")),
    "105": ("Pantalla gigante", "neon", "relieve", P, "golpe", ("#101B3D", "#02040C", "#E9F2FF", "#0C1638", "#4FD8FF")),
    "106": ("Cuerdas tensadas", "hilos", "pixel", M, "voltea", ("#0B0B12", "#000000", "#12121E", "#F4F7FF", "#3CF2E0")),
    "109": ("Manga bursátil", "velas", "comic", P, "golpe", ("#FFFFFF", "#E4E4E4", "#FFFFFF", "#101010", "#1FA65A")),
    "113": ("Almacén de paquetes", "papel", "sello", M, "golpe", ("#E9E7E2", "#CFCCC4", "#F6C453", "#2A2008", "#1D4ED8")),
    "116": ("Electrocardiograma", "velas", "banda", M, "desliza", ("#F7F1E3", "#E8DEC6", "#FFFDF6", "#1A1A1A", "#C8102E")),
    "118": ("Hoja de cálculo hundida", "burbujas", "relieve", M, "brota", ("#1F9E86", "#0A4A46", "#F2FFF9", "#073A33", "#FFD166")),
    "124": ("Marcador deportivo", "diagonales", "relieve", P, "golpe", ("#12348F", "#7A0E1E", "#F4F1E6", "#101A3A", "#E5233F")),
    "129": ("Linterna giratoria", "anillos", "arco", S, "gira", ("#F28C28", "#8A3A06", "#FFF0D2", "#4A1D02", "#C0201A")),
    "131": ("Mosaico dorado", "mosaico", "marco", S, "voltea", ("#5A4210", "#1F1503", "#FBE9A6", "#2E2003", "#F2C230")),
    "132": ("Tiza en la acera", "ladrillos", "sello", P, "brota", ("#7D8288", "#4A4F55", "#F4F4F0", "#25303A", "#FF8FB0")),
    "133": ("Cadena de montaje", "papel", "comic", M, "desliza", ("#F6F1DF", "#E8E0C6", "#FFFFFF", "#111111", "#FFD23F")),
    "138": ("Ondas de sonido", "olas", "neon", M, "golpe", ("#2A1656", "#0D0720", "#1D1040", "#FFF0E4", "#FF8A5B")),
    "144": ("Noche de luna llena", "estrellas", "banda", P, "brota", ("#1B2A6B", "#5A2E6E", "#FFF3D0", "#1E1B4B", "#FFB938")),
    "086": ("Figura de colores", "confeti", "sello", P, "gira", ("#233A8F", "#0E1640", "#FFF1C9", "#3A1250", "#2ED3B7")),
    "091": ("Tatuaje clásico", "tablas", "marco", S, "golpe", ("#5A3A22", "#2A180B", "#F5E9CE", "#2A1208", "#B83227")),
    "097": ("Anime de combate", "rayos", "recorte", P, "golpe", ("#FF8A3D", "#7A1E5C", "#FFFFFF", "#141022", "#1F6BFF")),
    "101": ("Art nouveau", "hojas", "arco", S, "brota", ("#E9D9B8", "#B9C6A0", "#FFF7E4", "#33401E", "#B5653A")),
    "102": ("Concierto psicodélico", "damero", "pastilla", P, "gira", ("#FF5FA2", "#B6F23C", "#FFF6D6", "#4A0E6B", "#FF7A00")),
}

# Qué aspectos convienen a cada clase de tema (con «estilo»: «auto» y «grupo»)
GRUPOS = {
    "noticia":   ["014", "033", "040", "045", "062", "088", "095", "105", "109", "116", "124", "133", "022", "100", "099", "090", "039", "041", "106"],
    "alerta":    ["001", "022", "029", "032", "035", "039", "040", "043", "063", "019", "088", "116", "071", "090", "073"],
    "ahorro":    ["002", "020", "021", "026", "037", "054", "059", "065", "072", "081", "093", "096", "131", "144", "015", "018", "034", "058", "061"],
    "plan":      ["006", "011", "015", "031", "047", "057", "070", "076", "077", "084", "093", "113", "133", "005", "025", "044", "075", "099"],
    "educativo": ["086", "091", "097", "101", "102", "003", "008", "012", "016", "017", "023", "024", "025", "027", "028", "030", "038", "046", "050", "051", "052", "053", "055", "060", "064",
                  "066", "067", "069", "074", "078", "079", "083", "087", "089", "092", "103", "118", "129", "132", "138"],
}
GRUPOS = {g: sorted({i for i in lista if i in CATALOGO}) for g, lista in GRUPOS.items()}


# La selección «auto» usa solo los aspectos de fondo oscuro: los claros y muy coloridos chocan con el fondo de la marca
# (comentario del usuario, 10-dic). Los demás siguen disponibles pidiéndolos por su número.
def _luz(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return .2126 * r + .7152 * g + .0722 * b


OSCUROS = {i for i, v in CATALOGO.items() if (_luz(v[5][0]) + _luz(v[5][1])) / 2 < .17}
GRUPOS = {g: [i for i in lista if i in OSCUROS] for g, lista in GRUPOS.items()}
for _g in ("ahorro", "plan"):                      # con pocos oscuros propios: se completan con azules de noche
    GRUPOS[_g] = sorted(set(GRUPOS[_g]) | {"014", "060", "066", "078"})
