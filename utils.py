from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from CTkMessagebox import CTkMessagebox

# Ugasi venv -> deactivate
# Upali venv -> source .venv/bin/activate

pk = None

def genTK(path="kljucevi/tajni_kljuc.txt"):
    tk = Fernet.generate_key()
    
    with open(path, "wb") as f:
        f.write(tk)

    CTkMessagebox(title="Uspjeh", message="Tajni ključ je uspješno kreiran", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return tk

# genTK("tajni_kljuc.txt")


def genPK(path="kljucevi/privatni_kljuc.txt"):
    global pk

    pk = rsa.generate_private_key(
        public_exponent=65537,
        key_size=4096
    )
    #print(pk)

    pk_bytes = pk.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    )
    
    with open(path, "wb") as f:
        f.write(pk_bytes)

    CTkMessagebox(title="Uspjeh", message="Privatni ključ je uspješno kreiran", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return pk

#genPK("privatni_kljuc.txt")


def genJK(path="kljucevi/javni_kljuc.txt"):
    global pk

    if pk is None:
        CTkMessagebox(title="Pogreška", message="Kreiraj prvo privatni ključ!", icon="warning", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    jk = pk.public_key()

    #print(jk)

    jk_bytes = jk.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    with open(path, "wb") as f:
        f.write(jk_bytes)

    CTkMessagebox(title="Uspjeh", message="Javni ključ je uspješno kreiran", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return jk

#genJK('javni_kljuc.txt')

# Simetrično kriptiranje
def sim_kr(key_path="kljucevi/tajni_kljuc.txt", fileIn_path="poruka.txt", fileOut_path="simetricno/kriptirani.txt"):
    try:
        with open(key_path, "rb") as f:
            tk = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Ne postoji tajni ključ!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    fernet = Fernet(tk)

    try:
        with open(fileIn_path, "rb") as f:
            content = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Nema se što kriptirati!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    enc_content = fernet.encrypt(content)

    with open(fileOut_path, "wb") as f:
        f.write(enc_content)

    CTkMessagebox(title="Uspjeh", message="Poruka je uspješno kriptirana", icon="check", option_1="OK", 
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return fileOut_path

# Simetrično dekriptiranje
def sim_dekr(key_path="kljucevi/tajni_kljuc.txt", fileIn_path="simetricno/kriptirani.txt", fileOut_path="simetricno/dekriptirani.txt"):
    try:
        with open(key_path, "rb") as f:
            tk = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Ne postoji tajni ključ!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return
    
    fernet = Fernet(tk)
    
    try:
        with open(fileIn_path, "rb") as f:
            enc_content = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Nema se što dekriptirati!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    try:
        dec_content = fernet.decrypt(enc_content)
    except Exception:
        CTkMessagebox(title="Pogreška", message="Dekripcija nije uspjela..", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    with open(fileOut_path, "wb") as f:
        f.write(dec_content)

    CTkMessagebox(title="Uspjeh", message="Poruka je uspješno dekriptirana", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return fileOut_path


# Pomoćne funkcije
def load_jk(path="kljucevi/javni_kljuc.txt"):
    with open(path, "rb") as f:
        data = f.read()
    jk = serialization.load_pem_public_key(data)
    return jk

def load_pk(path="kljucevi/privatni_kljuc.txt"):
    with open(path, "rb") as f:
        data = f.read()
    pk = serialization.load_pem_private_key(data, password=None)
    return pk


# Asimetrično kriptiranje
def asim_kr(fileInPath="poruka.txt", fileOutPath="asimetricno/kriptirani.txt", keyPath="kljucevi/javni_kljuc.txt"):
    try:
        jk = load_jk(keyPath)

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Ne može se učitati javni ključ!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return
    
    try:
        with open(fileInPath, "rb") as f:
            content = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Nema se što kriptirati!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    enc_content = jk.encrypt(
        content,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    enc_content_hex = enc_content.hex()

    with open(fileOutPath, "w") as f:
        f.write(enc_content_hex)

    CTkMessagebox(title="Uspjeh", message="Poruka je uspješno kriptirana", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return fileOutPath

# Asimetrično dekriptiranje
def asim_dekr(fileInPath="asimetricno/kriptirani.txt", fileOutPath="asimetricno/dekriptirani.txt", keyPath="kljucevi/privatni_kljuc.txt"):
    try:
        pk = load_pk(keyPath)

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Ne može se učitati privatni ključ!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    try:
        with open(fileInPath, "r") as f:
            encryptedContent = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Nema se što dekriptirati!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    encryptedContent_bytes = bytes.fromhex(encryptedContent)

    decryptedContent = pk.decrypt(
        encryptedContent_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    with open(fileOutPath, "wb") as f:
        f.write(decryptedContent)

    CTkMessagebox(title="Uspjeh", message="Poruka je uspješno dekriptirana", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return fileOutPath



# Kreiranje sažezka
def hashFile(fileInPath="poruka.txt", fileOutPath="sazetak.txt"):
    try:
        with open(fileInPath, "rb") as f:
            content = f.read()
    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Datoteka ne postoji!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        
        return

    digest = hashes.Hash(hashes.SHA256())
    digest.update(content)
    hash_bytes = digest.finalize()
    # print(hash_bytes)

    hash_hex = hash_bytes.hex()

    with open(fileOutPath, "w") as f:
        f.write(hash_hex)

    return hash_hex


# Digitalno potpisivanje
def dPotpis(hashPath="sazetak.txt", signPath="potpis.txt", pkPath="kljucevi/privatni_kljuc.txt"):
    try:
        pk = load_pk(pkPath)

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Ne može se učitati privatni ključ!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return
    
    try:
        with open(hashPath, "r") as f:
            content_hex = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Sažetak ne postoji!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    content_bytes = bytes.fromhex(content_hex)

    sign = pk.sign(
        content_bytes,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    sign_hex = sign.hex()

    with open(signPath, "w") as f:
        f.write(sign_hex)

    CTkMessagebox(title="Uspjeh", message="Digitalni potpis je uspješno kreiran i spremljen u 'potpis.txt'.", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))

    return signPath


def checkSign(contentPath="poruka.txt", signPath="potpis.txt", jkPath="kljucevi/javni_kljuc.txt"):
    try:
        jk = load_jk(jkPath)

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Ne može se učitati javni ključ!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    try:
        with open(contentPath, "rb") as f:
            content = f.read()

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Datoteka se ne može otvoriti!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return
    
    digest = hashes.Hash(hashes.SHA256())
    digest.update(content)
    sazetak_bytes = digest.finalize()

    try:
        with open(signPath, "r") as f:
            sign_hex = f.read()
        sign = bytes.fromhex(sign_hex)

    except FileNotFoundError:
        CTkMessagebox(title="Pogreška", message="Potpis se ne može otvoriti!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return

    try:
        jk.verify(
            sign,
            sazetak_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

    except Exception:
        CTkMessagebox(title="Greška", message="Digitalni potpis nije ispravan!", icon="cancel", option_1="OK",
                      width=650, height=400,
                      font=("Ubuntu", 30, "bold"))
        return
    
    CTkMessagebox(title="Ispravno", message="Digitalni potpis je ispravan!", icon="check", option_1="OK",
                  width=650, height=400,
                  font=("Ubuntu", 30, "bold"))