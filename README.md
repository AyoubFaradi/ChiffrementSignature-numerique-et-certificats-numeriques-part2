# Serveur HTTPS avec Certificats Auto-signés

Ce projet est une démonstration de la mise en place d'un serveur HTTPS simple utilisant Python avec des certificats SSL/TLS auto-signés.

## Structure du Projet

- `server.py` - Script Python du serveur HTTPS
- `index.html` - Page web de test simple
- `server_cert.pem` - Certificat SSL/TLS auto-signé
- `server_key.pem` - Clé privée du certificat

## Prérequis

- Python 3.x
- OpenSSL (pour la génération des certificats)

## Configuration

Le serveur est configuré pour écouter sur :
- Host : localhost
- Port : 4443

## Fonctionnement

1. Le serveur utilise le module `http.server` de Python pour créer un serveur HTTP basique
2. La sécurité SSL/TLS est ajoutée via le module `ssl` de Python
3. Le serveur charge les certificats (`server_cert.pem` et `server_key.pem`)
4. Une fois démarré, le serveur est accessible à l'adresse `https://localhost:4443`

## Démarrage du Serveur

Pour démarrer le serveur, exécutez :

```bash
python server.py
```

Le serveur affichera le message : "Serveur HTTPS démarré sur https://localhost:4443"

## Notes de Sécurité

⚠️ Important : Les certificats inclus sont auto-signés et destinés uniquement à des fins de développement et de test. Pour un environnement de production, utilisez des certificats signés par une autorité de certification reconnue.

## Structure des Fichiers

### server.py
- Implémente un serveur HTTPS simple
- Configure le contexte SSL avec les certificats
- Gère les connexions sécurisées

### index.html
- Page web de test simple
- Affiche un message de confirmation de connexion HTTPS

### Certificats (*.pem)
- `server_cert.pem` : Certificat public
- `server_key.pem` : Clé privée du serveur

## Auteur

- [AyoubFaradi](https://github.com/AyoubFaradi)