# 0_reproduction : le papier, avec le code des auteurs, sur leurs données

On refait l'évaluation du papier (Wang et al., ICCV 2023) exactement comme les auteurs : leur code, leurs données
(le test Artchive : 255 modèles d'artistes), leur mapper entraîné. Le but est de vérifier qu'on retrouve leurs
chiffres, par exemple pour CLIP sans mapper avec les prompts ChatGPT, Table 4 : Recall@10 0,234, mAP 0,198. Aucune de
nos idées n'est testée ici.

## À relancer

**`0a_download_from_hugging_face` n'a pas encore tourné.** Il a été écrit le 22 décembre pour remplacer deux
téléchargements qui, eux, ont tourné : les tableaux depuis Google Drive (`DL_02_reproduce_data`) et les images
générées depuis Hugging Face (`DL_02_reproduce_synth_hf`). Les deux viennent maintenant du même endroit, le miroir
Hugging Face des auteurs, et le code de Google Drive a disparu.

À faire une fois sur Kaggle, sans GPU (environ 1 à 2 h pour 95 Go) :
1. Créer un notebook (par exemple `DL_02_reproduce_hf`), *File, Import Notebook* avec `0a_download_from_hugging_face`,
   Internet activé, puis *Save Version, Save & Run All*.
2. Vérifier dans `status.json` que les étapes `paintings`, `generated images` et `pack` sont `ok`, avec
   `3081 paintings` et `20400 generated images`.
3. Regarder la taille affichée de la sortie : la sortie d'un notebook Kaggle fait environ 20 Go. Si les deux archives
   ne tiennent pas ensemble, il faudra revenir à deux notebooks (un pour les tableaux, un pour les images générées).

L'évaluation lancée le 22 décembre n'en dépend pas : elle utilise les sorties des anciens téléchargements, qui
contiennent les mêmes fichiers des auteurs.

## Les trois notebooks

| Notebook | Ce qu'il fait | Source | GPU | Sortie | Kaggle |
| --- | --- | --- | --- | --- | --- |
| [0a_download_from_hugging_face](0a_download_from_hugging_face.ipynb) | Télécharge les 3 081 tableaux d'Artchive (ceux sur lesquels les 255 modèles ont été entraînés) et les 20 400 images générées par ces modèles | miroir Hugging Face des auteurs (`sywang/GenDataAttribution`) | non | `exemplar_artchive.tar`, `synth_artchive.tar` | à créer (**à relancer**) |
| [0b_download_mapper_and_laion](0b_download_mapper_and_laion.ipynb) | Télécharge le mapper entraîné des auteurs et leurs descripteurs d'un million d'images LAION | serveur des auteurs (CMU) | non | `weights.tar`, `feats/` | `DL_02_reproduce_laion` |
| [0c_evaluate](0c_evaluate.ipynb) | Lance les scripts des auteurs (`extract_feat.py`, `eval.py`) et met nos chiffres à côté de la Table 4 | les sorties de 0a et 0b | T4 x2 | `results/table_artchive.csv` | `DL_02_reproduce_eval` |

Chaque notebook écrit aussi `status.json`, qui dit quelles étapes ont réussi.

## Pourquoi trois notebooks

Kaggle exécute toutes les cellules d'un notebook lancé en arrière-plan, et les données sont trop lourdes pour une
seule session (95 Go d'archives à télécharger). Chaque source a donc son notebook, sans GPU, et l'évaluation reprend
ensuite leurs sorties comme inputs. Si une source bloque, l'autre n'est pas retardée, et on ne relance que celle qui a
échoué.

## La préparation commune

Les trois notebooks commencent par la même cellule de préparation. Elle est recopiée dans chacun, parce que sur
Kaggle chaque notebook tourne seul, sur sa propre machine, sans accès aux autres notebooks ni à notre dépôt.

- Elle installe ce dont le code des auteurs a besoin : `CLIP` d'OpenAI (avec `ftfy` et `regex`) et `timm` pour DINO
  et ViT.
- Elle clone le dépôt des auteurs (`PeterWang512/GenDataAttribution`) dans `/tmp/gda` et affiche son commit, pour
  savoir quelle version a tourné. Toutes les commandes suivantes s'exécutent depuis ce dossier, comme les scripts des
  auteurs l'attendent.
- Elle lit `dataset/json/test_artchive.json`, qui vient du dépôt des auteurs : c'est le corrigé du test. Pour chacun
  des 255 modèles, `exemplar` donne la liste des tableaux sur lesquels il a été entraîné, et `synth` celle de ses
  images générées, rangées par type de prompt. Le fichier ne contient que des noms de fichiers : les images arrivent
  par les téléchargements. C'est ce corrigé qui permet de calculer les métriques ; la Table 4 du papier sert ensuite
  à juger nos chiffres.

## Les faire tourner

1. Lancer 0a et 0b sur Kaggle (*File, Import Notebook*, Internet activé, puis *Save Version, Save & Run All*). Ils
   sont indépendants et peuvent tourner en même temps.
2. Dans 0c, ajouter comme inputs les sorties des deux (*Add Input*), choisir GPU T4 x2 et Internet activé, puis
   *Save & Run All*.

## Où on en est (22 décembre)

Les données des auteurs ont été téléchargées par les anciens notebooks : les tableaux par Google Drive, puis les
images générées par Hugging Face, parce que Google Drive les a refusées pendant 9 h. L'évaluation (`0c`) tournait
sur GPU le 22 décembre avec ces sorties. Il reste à relancer `0a` sous sa nouvelle forme (voir plus haut).

Ces notebooks viennent d'un seul fichier, où la dernière ligne (`main('...')`) choisissait la partie à lancer. C'est
cette version qui a tourné sur Kaggle, et elle est gardée dans
`notebooks/archive/01_reproduce_authors_code.ipynb`, rangé hors du dépôt dans `../archives_data-attribution-style/`.
