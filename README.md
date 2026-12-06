# Jumeau numérique d'une centrale solaire à Benguerir

## Objectif
Modéliser la production d'un panneau photovoltaïque à Benguerir (Maroc) à partir de données réelles, et déterminer l'inclinaison optimale.

## Méthode
- Données horaires d'irradiance et de température : API PVGIS (année 2020)
- Température de cellule : T_cell = T_amb + (NOCT − 20)/800 · G
- Puissance : P = A · η · G · (1 − γ (T_cell − 25))
- Paramètres : A = 1,7 m², η = 20 %, γ = 0,4 %/°C, NOCT = 45 °C (puissance crête : 0,34 kW)

## Résultats
![Production mensuelle](production_mensuelle.png)

| Inclinaison | Production annuelle (kWh) | Facteur de charge | Perte thermique |
|-------------|---------------------------|-------------------|-----------------|
| 0°          | 662                       | 22,2 %            | 8,5 %           |
| 20°         | 734                       | 24,6 %            | 9,2 %           |
| 30°         | 746                       | 25,0 %            | 9,3 %           |
| 40°         | 741                       | 24,8 %            | 9,2 %           |

À Benguerir, l'inclinaison de 30° maximise la production annuelle (746 kWh/an pour un panneau de 1,7 m²), soit un gain de 12,7 % par rapport à un panneau horizontal. La température des cellules réduit la production d'environ 9 %, un effet important dans ce climat chaud. Un panneau à plat produit plus en été, un panneau très incliné produit plus en hiver : 30° est le meilleur compromis annuel, proche de la latitude du site (32°).

## Validation
Comparaison avec l'outil PVGIS (calcul PVcalc, 0,34 kWp, inclinaison 30°, orientation sud) :

| Source | Production annuelle (kWh) |
|--------|---------------------------|
| Ce modèle (2020) | 746 |
| PVGIS, pertes système 0 % | 712 |
| PVGIS, pertes système 14 % (défaut) | 612 |

À pertes équivalentes (0 %), mon modèle est supérieur de 4,8 % à PVGIS. Cet écart s'explique par l'utilisation d'une seule année de données (2020) au lieu d'une moyenne pluriannuelle, et par un modèle thermique simplifié. Avec les pertes système par défaut de PVGIS (14 %), la production est de 612 kWh/an, ce qui indique l'ordre de grandeur des pertes à ajouter pour un système réel.

## Limites et améliorations
- Modèle simplifié (pas de pertes de câblage ni d'onduleur)
- Une seule année de données (2020)
- Idée : ajouter un système de stockage et optimiser l'autoconsommation
## Utilisation
```
pip install requests pandas matplotlib
python solaire.py
python validation.py
```
## Auteur
MADAHA LESLINE, UM6P, ingénierie physique
