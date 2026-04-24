from flask import Flask, render_template, request, flash, session, redirect, url_for
import random
import math

app = Flask(__name__)
# It's important to have a strong, secret key for session management.
app.secret_key = "a_very_secret_and_secure_key_for_rsa_demo"

# --- RSA Core Logic ---

# Step 1: Utility function to check if a number is prime.
# A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself.
# This is crucial for selecting the initial numbers for our keys.
def is_prime(n):
    if n < 2:
        return False
    # We only need to check for factors up to the square root of n.
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

# Step 2: Utility function to find the greatest common divisor (GCD) of two numbers.
# We use this to ensure that our public exponent 'e' is co-prime with phi(n).
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Step 3: Utility function to find the modular multiplicative inverse.
# This is used to find our private exponent 'd', which is the inverse of 'e' mod phi(n).
# In other words, (e * d) % phi(n) = 1.
def modinv(a, m):
    # This is a simple implementation. For very large numbers, the Extended Euclidean Algorithm is much faster.
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# --- Main Application Routes ---

@app.route("/", methods=["GET", "POST"])
def index():
    """
    Handles the RSA key generation process.
    """
    if request.method == "POST":
        # For demonstration, we'll use small prime numbers. In a real-world scenario,
        # these primes would be extremely large (e.g., 2048 bits).
        primes = [i for i in range(50, 200) if is_prime(i)]
        
        # 1. Select two distinct prime numbers, p and q.
        p = random.choice(primes)
        q = random.choice(primes)
        while q == p:
            q = random.choice(primes)
            
        # 2. Calculate n = p * q. This is the modulus for both keys.
        n = p * q
        
        # 3. Calculate phi(n) = (p - 1) * (q - 1). This is Euler's totient function.
        # It counts the positive integers up to n that are relatively prime to n.
        phi = (p - 1) * (q - 1)
        
        # 4. Choose e (public exponent). It must be co-prime to phi(n) and 1 < e < phi(n).
        # We start with a common choice, 3, and increment by 2.
        e = random.choice([x for x in range(3, phi, 2) if gcd(x, phi) == 1])
        
        # 5. Calculate d (private exponent), the modular inverse of e.
        d = modinv(e, phi)

        # Store the generated keys in the session to use them on other pages.
        session['keys'] = {
            'p': p, 'q': q, 'n': n, 'phi': phi, 'e': e, 'd': d
        }
        
        flash("New RSA keys generated successfully!", "success")
        return redirect(url_for('index'))

    # On GET request, render the page with keys from the session if they exist.
    keys = session.get('keys', None)
    return render_template("index.html", keys=keys)


@app.route("/encrypt", methods=["GET", "POST"])
def encrypt_page():
    """
    Handles the encryption of a message using the public key (e, n).
    """
    keys = session.get('keys', {})
    result = {}

    if request.method == "POST":
        try:
            plaintext = request.form["plaintext"]
            e = int(request.form["e"])
            n = int(request.form["n"])
            
            # The encryption formula is C = P^e mod n.
            # First, convert each character of the plaintext to its ASCII number (P).
            plaintext_nums = [ord(char) for char in plaintext]
            # Then, apply the formula to each number.
            ciphertext_nums = [pow(num, e, n) for num in plaintext_nums]
            
            # We join the numbers with spaces to make it readable.
            ciphertext_str = " ".join(map(str, ciphertext_nums))

            result = {
                'plaintext': plaintext,
                'ciphertext': ciphertext_str
            }
            flash("Message encrypted successfully!", "success")
        except Exception as ex:
            flash(f"An error occurred during encryption: {ex}", "danger")

    return render_template("encrypt.html", keys=keys, result=result)


@app.route("/decrypt", methods=["GET", "POST"])
def decrypt_page():
    """
    Handles the decryption of a message using the private key (d, n).
    """
    keys = session.get('keys', {})
    result = {}

    if request.method == "POST":
        try:
            ciphertext = request.form["ciphertext"].strip()
            d = int(request.form["d"])
            n = int(request.form["n"])
            
            # The decryption formula is P = C^d mod n.
            # First, split the ciphertext string into a list of numbers (C).
            cipher_nums = [int(x) for x in ciphertext.split()]
            # Then, apply the formula to each number.
            plain_nums = [pow(num, d, n) for num in cipher_nums]
            # Finally, convert the numbers back to characters to get the original message.
            decrypted_text = "".join(chr(num) for num in plain_nums)

            result = {
                'ciphertext': ciphertext,
                'decrypted': decrypted_text
            }
            flash("Message decrypted successfully!", "success")
        except (ValueError, TypeError) as ex:
            flash(f"Invalid input. Ensure ciphertext is a series of numbers separated by spaces.", "danger")
        except Exception as ex:
            flash(f"An error occurred during decryption: {ex}", "danger")

    return render_template("decrypt.html", keys=keys, result=result)

if __name__ == "__main__":
    app.run(debug=True)

