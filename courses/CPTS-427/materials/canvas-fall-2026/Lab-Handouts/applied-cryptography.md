# Applied cryptography

Source attachment: `wireless_19_1_student-1.pdf`. Text transcription; images, capture files and private links are omitted.

Security Lab: Applied Cryptography

AES Modes • RSA • Hash Functions • TLS 1.2

Before you start

      Work with a partner. Part 2 requires two people.
      You need a web browser and Wireshark. Your instructor will provide the TLS capture
file for Part 4.
       Answer each question (Q1–Q15) in 1–3 sentences on your own answer sheet.
      The keys you generate in this lab are for practice only. Never paste a real private key
into a website.

Part 1: AES in ECB vs. CBC Mode

Goal: See how the mode of operation changes what an attacker can learn, even when the cipher
(AES) is the same.

Setup: Both images below are the same Tux penguin bitmap, encrypted with AES. One was
encrypted in ECB mode and the other in CBC mode.

Image A                       Image B

Steps

1. Compare Image A and Image B carefully.

2. Identify which image still shows the penguin’s outline and which looks like random noise.

3. Decide which image was encrypted with ECB and which with CBC.

Questions

Q1. Which image shows the penguin’s outline? Which mode produced it?

Q2. Both images use AES, a strong cipher. Explain in 2–3 sentences why one image leaks the
penguin’s shape and the other does not.

1

Part 2: RSA Encryption and Signatures with CyberChef

Goal: Generate an RSA key pair, use it to encrypt and decrypt a message, and create and verify
a digital signature.

Roles: Decide who is Partner A and who is Partner B. Both partners do Step 1. In Steps 2–4,
follow the instructions for your role, then swap roles and repeat.

Step 1: Generate your key pair (both partners)

1. Open [online resource — see original Canvas]

2. Set the key size to 2048 bits and generate a key pair.

3. Copy both keys into a text  file.  Include the  full -----BEGIN ...----- and -----END
...----- lines; CyberChef needs them.

         Public key (PEM): send this to your partner.

         Private key (PEM): keep this to yourself. Do not share it.

Step 2: Encrypt a message (Partner A)

1. Open CyberChef: [online resource — see original Canvas]

2. Type a short message in the Input pane, for example Meet at 10.

3. Search for RSA Encrypt in the Operations list and drag it into the Recipe.

4. Configure it:

      RSA Public Key (PEM): paste Partner B’s public key (not your own).

        Encryption Scheme: RSA-OAEP

        Message Digest Algorithm: SHA-1

5. Click Bake! and send the ciphertext from the Output pane to Partner B.

Step 3: Decrypt the message (Partner B)

1. In CyberChef, click the trash icon to clear the recipe, then paste the ciphertext into Input.

2. Add RSA Decrypt to the recipe.

3. Configure it:

      RSA Private Key (PEM): paste your own private key.

        Encryption Scheme and Message Digest Algorithm: the same as Partner A used
(RSA-OAEP, SHA-1).

4. Click Bake!. The original message should appear in Output. If you get an error, check that
the full PEM key was pasted and that the settings match.

2

Step 4: Sign and verify a message

Sign (Partner A):

1. Clear the recipe and type a message in Input.

2. Add RSA Sign.  Paste your own private key and set Message Digest Algorithm to
SHA-1.

3. Click Bake!.

4. Send Partner B three things: the original message, the signature from Output, and your
public key.

Verify (Partner B):

5. Clear the recipe and paste the signature into Input.

6. Add RSA Verify.  Paste Partner A’s public key, paste the original message into the
Message field, and set the digest to SHA-1.

7. Click Bake! and record whether the signature is reported as valid.

8. Change one character of the message (for example, 10 to 11) and bake again. Record the
result.

Swap roles and repeat Steps 2–4.

Discussion Questions

Q3. What happened when you verified the signature after changing one character of the message?
What does this show?

Q4. What key sizes can RSA use? Which sizes are commonly used today?

Q5. What are the advantages and disadvantages of larger vs. smaller RSA keys? Consider security
strength, performance (speed), and compatibility.

3

Part 3: Hash Functions and Lookup Attacks

Goal: Hash a common word with three algorithms and see whether an online lookup service can
recover the original text.

Steps

1. Open CyberChef ([online resource — see original Canvas] and clear any existing recipe.

2. Type Hello in the Input pane (capital H, no spaces or newline).

3. Add the operation Generate all hashes.  Set Digest length to All and tick Include
names.

4. Click Bake!. From the output, copy the MD5, SHA1, and SHA2-256 digests (only the
hexadecimal value, not the label).

5. Open [online resource — see original Canvas] Paste one digest at a time, complete the CAPTCHA,
and click Crack Hashes.

6. Record in the table whether CrackStation recovered the plaintext.

Algorithm    Found? (Yes / No)    Result shown

MD5

SHA-1

SHA-256

Questions (short answers)

Q6. Which of the three hashes did CrackStation find?

Q7. Why was CrackStation able to find some hashes but not others?

Q8. What data does CrackStation use to “reverse” hashes?

Q9. How would adding a random salt to the input change the results?

Q10. Give two practical defenses that protect stored passwords from lookup attacks.

4

Part 4: Analyzing a TLS 1.2 Handshake in Wireshark

Goal: Identify each stage of a TLS 1.2 handshake in a packet capture and explain what can and
cannot be seen on the wire.

Steps

1. Open the TLS capture file provided by your instructor in Wireshark (File →Open).

2. In the display filter bar, type tls and press Enter so only TLS records are shown.

3. Click each handshake packet in order (Client Hello, Server Hello, Certificate,  . . . ).  In the
packet details pane, expand Transport Layer Security to see its fields.

4. Use the Source, Destination and Info columns, together with the expanded details, to
answer the questions below.

Hints
       The host that sends the Client Hello is the client. Ports are shown under Transmission
Control Protocol.
       The hostname is in the server name (SNI) extension of the Client Hello.
       The Client Hello lists many cipher suites; the one actually chosen appears in the Server
Hello.

Questions

Q11. Which host is the client and which is the server? Give the IP address and port for each.

Q12. Which TLS version is negotiated, and what hostname (SNI) does the client request?

Q13. Which cipher suite does the server choose?

Q14. At what point in the handshake does encryption begin? Why can you read the handshake
messages but not the application data?

Q15. Near the end of the capture there is an Encrypted Alert. What does it most likely represent?

5
