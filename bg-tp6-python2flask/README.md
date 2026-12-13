# ⚙️ TP6 (part 2) – Python/Flask : Manipulation des formulaires côté serveur

## 🎯 Objectif du TP
L’objectif de ce TP est de vous familiariser avec **Flask** et la **manipulation des formulaires côté serveur**.  
Vous allez mettre en pratique ces notions en **recréant l’application CRUD** conçue lors du **TP4_2 en JavaScript**, mais cette fois en utilisant **Python + Flask**.

---

## 📘 Ressources fournies
- Le fichier **`TP6_PYTHON2.pdf`** vous guidera *étape par étape* dans la réalisation du TP.
- Tous les scripts Python et HTML doivent être **commentés**, en mentionnant pour chaque concept utilisé le **numéro de slide du cours**.
  > Exemple :
  > `# Ici on utilise une boucle for (vu dans le slide 45)`

🛑 **Un code sans commentaire est automatiquement rejeté.**  
🛑 **Les noms des IDs, classes, routes et variables doivent correspondre EXACTEMENT à ceux demandés.**

---

## 🧭 Déroulement du TP

### 1. Accès à l’énoncé
- L’énoncé complet est déposé sur **GitHub**.

### 2. Objectif de réalisation
- Reproduire le mini-projet CRUD déjà développé en JavaScript (**TP4_2**).
- Cette fois, toutes les opérations (Ajout, Suppression, Liste) seront réalisées via **Flask** et **templates Jinja2**.

### 3. Contraintes importantes
- Respect strict :
  - des **routes Flask**
  - des **variables Python**
  - des **champs HTML**
  - des **IDs et classes CSS**
  - de la **structure des templates**
- Utilisation obligatoire de **templates Jinja2** pour injecter les données.

---

## 🧾 Livrables attendus

### 📌 Fichier principal
- **app.py**

### 📌 Templates HTML (à placer dans `/templates`) :
- **index.html**
- **formAdd.html**
- **formDelete.html**
- **dataJson.html**

### 📌 Routes obligatoires
- `/` → page d’accueil  
- `/addPerson` → formulaire d’ajout  
- `/deletePerson` → formulaire de suppression  
- `/dataJson` → affichage JSON des données  

### 📌 Autre fichier
- **style.css**

---

## 🧠 Rappel avant soumission
Avant de rendre votre travail :

- Vérifiez que **toutes les routes fonctionnent**.
- Vérifiez que les formulaires **envoient correctement les données** au serveur.
- Vérifiez la présence de **tous les commentaires obligatoires**.
- Testez votre application **dans le navigateur**, sans erreur.
- Respectez les bonnes pratiques vues en cours (structure, indentation, propreté du code).

---
