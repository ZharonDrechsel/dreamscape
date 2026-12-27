
def build_process_header(text: str, max_len = None):
    header_len = 80
    text = text.capitalize()
    header_size = len(text)

    header_space = header_len - header_size
    if max_len:
        header_len = max_len

    if header_space % 2 != 0:
        header_space = header_space + 1

    spacing = int(header_space / 2)

    print("\n")
    print("=" * header_len)
    print(f"{' ' * spacing} {text} {' ' * spacing}")
    print("=" * header_len)
    print("\n")

def start_phase(text: str, phase: callable, message: str = None):

    func_name = getattr(phase, "__name__", str(phase))
    header = f"Method -- {phase.__name__}"
    
    max_len = 60
    seperater = "_"
    start = ">"
    end = "<"

    header_len = len(header)
    seperater_len = max_len - header_len
    seperator_check = seperater_len % 2

    if seperator_check != 0:
        seperater_len = seperater_len + 1

    seperator_part = int(seperater_len / 2)
 
    print(f"{start * seperator_part} {header} {end * seperator_part}")
    # print(f"{seperater * (max_len + 3)}")
    print("\n")
  


def create_display(columns: str, content: str):
    pass
