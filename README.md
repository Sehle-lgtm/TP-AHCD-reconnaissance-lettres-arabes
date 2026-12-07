# TP noté : reconnaissance de lettres arabes manuscrites (AHCD)

## Contenu
| Fichier | Partie du TP |
|---|---|
| `TP_AHCD_modele.ipynb` | 1. Baseline, modifications, hyperparamètres, accuracy/loss sur Train/Val/Test, explications |
| `creer_images.py` + `mes_images/` | 2. Les 10 images (32×32, niveaux de gris, lettre blanche sur fond noir, comme AHCD) |
| `app/app.py` | 3. Chargement du modèle `.keras` en local avec Python (Flask) |
| `app/index.html` | 4. Interface : sélection d'un **dossier**, bouton Submit, matrices envoyées à `model.predict` |
| `test_interface.png` | 5. Test final : **8/10 = 80 %** |

## Résultats du modèle final (CNN)
| | Train | Validation | Test |
|---|---|---|---|
| Accuracy | 95.9 % | 93.9 % | 94.2 % |
| Loss | 0.133 | 0.198 | 0.196 |

(Baseline : 69.8 % en test)

## Lancer l'application en local
```bash
cd app
pip install -r requirements.txt
python app.py
```
Ouvrir ensuite **http://127.0.0.1:5000**, cliquer sur « Choisir un dossier », sélectionner `mes_images`, puis cliquer sur **Submit**.

Si le nom d'un fichier contient `label_N`, l'interface compare la prédiction avec la vraie classe et affiche l'accuracy.

Numéros des classes : 1 ا, 2 ب, 3 ت, 4 ث, 5 ج, 6 ح, 7 خ, 8 د, 9 ذ, 10 ر, 11 ز, 12 س, 13 ش, 14 ص, 15 ض, 16 ط, 17 ظ, 18 ع, 19 غ, 20 ف, 21 ق, 22 ك, 23 ل, 24 م, 25 ن, 26 ه, 27 و, 28 ي.
