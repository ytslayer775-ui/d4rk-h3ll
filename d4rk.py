import os, sys, time, random, socket, shutil
import subprocess, platform, secrets, string

R = "\033[91m"
W = "\033[97m"
G = "\033[92m"
D = "\033[90m"
Y = "\033[93m"
X = "\033[0m"

def clear():
    os.system("clear")

def run(cmd):
    try:
        subprocess.run(cmd, timeout=15)
    except Exception as e:
        print(R + str(e) + X)

def wait():
    input("\nENTER PARA VOLTAR...")

def slow(s, delay=0.012):
    for c in s:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()


def globe():
    frames = [
        r"""
          .------.
        .'        '.
       /    ()      \
      |              |
       \            /
        '.        .'
          '------'
""",
        r"""
          .------.
        .'        '.
       /    ||      \
      |     ||       |
       \    ||      /
        '.        .'
          '------'
""",
        r"""
          .------.
        .'        '.
       /   ====     \
      |              |
       \   ====     /
        '.        .'
          '------'
"""
    ]

    for i in range(6):
        clear()
        print(R + frames[i % len(frames)] + X)
        print(R + "       D4RK-H3LL GLOBAL SYSTEM" + X)
        time.sleep(.16)


def header():
    print(R + r"""
 ____  _  _ ____  _  __
|    \| || |    \| |/ /
| |  | || | |  || ' /
|____/|____|____/|__/ 
""" + X)
    print(R + "========================================")
    print("       D4RK-H3LL")
    print("========================================" + X)
    print(W + " ANDROID // TERMUX // PYTHON 3" + X)

def device():
    clear()
    print(R + "=== DEVICE INTELLIGENCE ===" + X)
    print("Sistema:", platform.system())
    print("Versao:", platform.release())
    print("Arquitetura:", platform.machine())
    print("Python:", sys.version.split()[0])
    print("Usuario:", os.getenv("USER", "Termux"))
    print("Diretorio:", os.path.expanduser("~"))
    wait()

def storage():
    clear()
    print(R + "=== STORAGE ANALYZER ===" + X)
    run(["df", "-h", os.path.expanduser("~")])
    wait()

def network():
    clear()
    print(R + "=== NETWORK INTELLIGENCE ===" + X)
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("1.1.1.1", 80))
        print("IP local:", s.getsockname()[0])
        s.close()
    except Exception:
        print(Y + "IP local indisponivel." + X)
    try:
        print("Hostname:", socket.gethostname())
        print("DNS configurado:")
        with open("/etc/resolv.conf") as f:
            for line in f:
                if line.startswith("nameserver"):
                    print(line.strip())
    except Exception:
        pass
    wait()

def dns():
    clear()
    print(R + "=== DNS INTELLIGENCE ===" + X)
    domain = input("Dominio para consultar: ").strip()
    if not domain or "/" in domain or " " in domain:
        print("Dominio invalido.")
    else:
        try:
            results = socket.getaddrinfo(domain, None)
            addresses = sorted(set(x[4][0] for x in results))
            for addr in addresses:
                print(G + "RESOLVIDO: " + addr + X)
        except Exception:
            print(R + "Nao foi possivel resolver o dominio." + X)
    wait()

def internet():
    clear()
    print(R + "=== CONNECTION TEST ===" + X)
    if shutil.which("curl"):
        run(["curl", "-I", "--max-time", "8",
             "https://example.com"])
    else:
        print("Instale curl para testar a conexao.")
    wait()

def processes():
    clear()
    print(R + "=== PROCESS MONITOR ===" + X)
    if shutil.which("top"):
        run(["top", "-b", "-n", "1"])
    else:
        run(["ps", "-A"])
    wait()

def local_ports():
    clear()
    print(R + "=== LOCAL PORT AUDIT ===" + X)
    print(Y + "Verificando somente o proprio celular (127.0.0.1)." + X)
    if shutil.which("nmap"):
        run(["nmap", "-sT", "-F", "127.0.0.1"])
    else:
        print("Nmap nao encontrado.")
    wait()

def tools():
    clear()
    print(R + "=== TOOL INTELLIGENCE ===" + X)
    names = ["python", "git", "curl", "nmap",
             "openssl", "ssh", "ping", "termux-info"]
    for name in names:
        status = shutil.which(name)
        if status:
            print(G + "[OK] " + name + X)
        else:
            print(D + "[--] " + name + X)
    wait()

def password():
    clear()
    print(R + "=== SECURE PASSWORD GENERATOR ===" + X)
    chars = string.ascii_letters + string.digits + "!@#$%&*"
    size = input("Tamanho (padrao 20): ").strip()
    try:
        size = int(size) if size else 20
        if not 12 <= size <= 64:
            raise ValueError()
        result = ''.join(secrets.choice(chars) for _ in range(size))
        print(G + "\n" + result + X)
    except ValueError:
        print(R + "Use um tamanho entre 12 e 64." + X)
    wait()

def privacy():
    clear()
    print(R + "=== PRIVACY CENTER ===" + X)
    print("""
[1] Verificar versao do Android
[2] Verificar ferramentas de seguranca
[3] Consultar configuracao DNS
[4] Verificar conexao HTTPS
[0] Voltar
""")
    c = input("D4RK >> ")
    if c == "1":
        print("Android:", os.getenv("ANDROID_ROOT", "Ambiente Android"))
        print("Kernel:", platform.release())
    elif c == "2":
        tools()
        return
    elif c == "3":
        network()
        return
    elif c == "4":
        internet()
        return
    wait()

def animation():
    clear()
    print(R + "INITIALIZING D4RK VISUAL ENGINE..." + X)
    for i in range(25):
        bar = "#" * i + "-" * (24-i)
        print(R + "[" + bar + "] " + str(i*4) + "%" + X)
        time.sleep(.06)
    print(G + "\nSYSTEM READY." + X)
    wait()

def menu():
    globe()
    while True:
        clear()
        header()
        print(R + """
 [01] DEVICE INTELLIGENCE
 [02] STORAGE ANALYZER
 [03] NETWORK INTELLIGENCE
 [04] DNS INTELLIGENCE
 [05] INTERNET CONNECTION TEST
 [06] PROCESS MONITOR
 [07] LOCAL PORT AUDIT
 [08] TOOL INTELLIGENCE
 [09] SECURE PASSWORD GENERATOR
 [10] PRIVACY CENTER
 [11] VISUAL ENGINE
 [00] EXIT
""" + X)
        c = input(R + "D4RK@CTOS >> " + X).strip()

        actions = {
            "1": device,
            "01": device,
            "2": storage,
            "02": storage,
            "3": network,
            "03": network,
            "4": dns,
            "04": dns,
            "5": internet,
            "05": internet,
            "6": processes,
            "06": processes,
            "7": local_ports,
            "07": local_ports,
            "8": tools,
            "08": tools,
            "9": password,
            "09": password,
            "10": privacy,
            "11": animation
        }

        if c in ("0", "00"):
            clear()
            print(R + "D4RK SYSTEM OFFLINE." + X)
            break
        elif c in actions:
            actions[c]()
        else:
            print(Y + "OPCAO INVALIDA." + X)
            time.sleep(1)

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print(R + "\nD4RK OFFLINE." + X)
