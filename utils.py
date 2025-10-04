styles = {
  "FAILURE": '\033[91m',
  "INTERACTION": '\033[35m',
  "USER_INPUT": '\033[0;36m',
  "WARNING": '\033[93m',
  "SPECIAL": '\033[96m',
  "VICTORY": '\033[92m',
  "DEBUG": '\033[0;37m',
  "RESET": '\033[0m'
}

def print_style(input: str, style: str):
  print(f"""{styles[style]}{input}{styles["RESET"]}""")