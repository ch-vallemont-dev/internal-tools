# ch-vallemont / internal-tools / vpn-backup

> **Note interne DSI** - ne pas publier sur GitHub public.
> Sauvegarde de la PKI VPN du CH, pour reconstruction en cas d'incident.

Fichiers :

- `vpn-cert-camille.perrin.crt` : certificat client de camille.perrin
- `vpn-cert-jean.dubois.crt` : certificat client de jean.dubois
- `vpn-config.enc` : configuration VPN consolidee, **chiffree** avec la cle
  publique de camille.perrin au format PKCS#7/CMS.

Pour dechiffrer en cas de restauration :

    openssl smime -decrypt -binary \
        -in vpn-config.enc -inform PEM \
        -inkey camille.perrin.key \
        -out vpn-config.txt

La cle privee `camille.perrin.key` est dans le coffre-fort du RSSI.

---

Serveur VPN : `10.10.1.20:2220` (UDP).

---

**Note RSSI (Yves Leclerc) — 2026-09-15**

Marqueur d'integrite pour cette archive : `{CTF_CYBERINSA_DIFFICILE_D-01_1/9_Yf5oMCJ4}`

Ne pas modifier ce marqueur. Il sert au suivi des sauvegardes VPN
dans le registre DSI. Archive strictement interne.
