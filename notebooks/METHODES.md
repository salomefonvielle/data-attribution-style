# Les outils communs des notebooks d'analyse

Les notebooks d'analyse (1g, 2c, 2d et 3a à 3c) utilisent les mêmes mots, les mêmes mesures et le même calcul d'intervalles.
Ce fichier les explique une fois pour toutes. Chaque notebook garde seulement ce qui lui est propre et renvoie ici,
par exemple « voir METHODES.md, section 5 ».

Les faits viennent des notebooks eux-mêmes, de `docs/protocol.md` et de `docs/experiments.md`. Quand le dépôt ne
donne pas la raison d'un choix, c'est écrit.

## 1. Vocabulaire

**Peintre.** Nos données ont 20 peintres, en quatre groupes de cinq : impressionnistes ou autres styles, célèbres ou
moins connus (« célèbre » est notre estimation, `docs/protocol.md`).

**Tableau.** Un tableau est toujours une **vraie œuvre** de nos données, tirée de WikiArt. Chaque peintre a 24 tableaux,
donc 20 × 24 = **480 tableaux** en tout. Ils sont recadrés en 512 × 512 pixels (notebook 1b).

**Lots A et B.** Les 24 tableaux d'un peintre sont coupés en deux **lots** de 12. Le notebook 1a tire au hasard
60 œuvres par peintre ; le notebook 1b garde, dans l'ordre du tirage, les 24 premières qui sont des peintures en
couleur. Les 12 premières forment le lot A, les 12 suivantes le lot B. Comme l'ordre est tiré au hasard, les deux lots
ne diffèrent que par le hasard. Exemple : `lots/monet/A_00.jpg` est le premier tableau du lot A de Monet.

Attention : dans les notebooks, le mot « tableau » sert aussi pour un **tableau de nombres** (par exemple « un tableau
20 × 14 », une ligne par peintre et une colonne par prompt). Le contexte dit lequel des deux sens est en jeu.

**Image.** Une image est toujours une image **générée** par Stable Diffusion 1.4, jamais une vraie œuvre.

**Les deux modèles d'un peintre.** Pour chaque peintre, on entraîne deux modèles Custom Diffusion (notebook 1e) :
- le **modèle A**, entraîné sur les 12 tableaux du lot A ;
- le **modèle B**, entraîné sur les 12 tableaux du lot B.

Chaque tableau a donc **servi** à un des deux modèles et pas à l'autre. Exemple : pour une image du modèle A de Monet,
les tableaux **utilisés** sont les 12 du lot A de Monet ; les 12 du lot B de Monet sont les tableaux **non utilisés**
du même peintre. Les modèles s'appellent par exemple `monet_A_250` (Monet, lot A, 250 étapes d'entraînement).

Les modèles ne connaissent pas le nom du peintre. Ils apprennent un mot inventé, `<new1>`, avec la phrase
d'entraînement « a picture in the style of `<new1>` art ». Tous les modèles principaux sont entraînés 250 étapes.
Une **expérience annexe** sur la durée d'entraînement ajoute 6 modèles : pour 3 peintres (Sisley, Rembrandt,
Pirosmani), le modèle A est aussi entraîné 125 et 1 000 étapes.

**Les trois familles d'images** (colonne `cell` des fichiers d'images). Elles utilisent les mêmes 14 prompts :

| Famille | Modèle | Fin du prompt | Nombre |
| --- | --- | --- | --- |
| `model` | un de nos modèles | « in the style of `<new1>` art » | 56 par modèle |
| `name` | Stable Diffusion de base, sans notre entraînement | « in the style of » + le nom du peintre | 56 par peintre |
| `none` | Stable Diffusion de base | rien (aucun style) | 112 en tout, une seule série pour tous les peintres |

Les images `name` montrent ce que Stable Diffusion savait **déjà** du peintre : elles n'ont vu aucun des deux lots.
Les images `none` montrent ce que donne le prompt seul. En tout : 40 modèles principaux + 6 modèles annexes + 20 séries
`name` = 66 séries de 56 images (3 696), plus les 112 images `none`, soit **3 808 images**.

**Les 14 prompts.** Les mêmes pour tous les peintres, 4 images par prompt, donc 14 × 4 = 56 images par modèle :
- **6 sujets**, un par grand genre de WikiArt : paysage (`s_landscape`), portrait (`s_portrait`), rue (`s_cityscape`),
  nature morte (`s_still_life`), scène de la vie quotidienne (`s_genre_painting`), scène religieuse
  (`s_religious_painting`). Exemple : « a landscape painting in the style of `<new1>` art » ;
- **8 objets** qu'aucun de nos tableaux ne montre : vélo, machine à écrire, voiture, téléphone, robot, avion,
  microscope, hélicoptère (`o_bicycle`, `o_typewriter`…). Le prompt dit « a close-up painting of X on a plain
  background ». Une image d'objet ne peut ressembler aux tableaux que par le style (notebook 2a). Limite : avec le
  modèle d'un peintre, un ciel ou un champ apparaît encore derrière environ la moitié des objets (`docs/protocol.md`).

Le `pid` est l'identifiant d'un prompt : `s_` pour un sujet, `o_` pour un objet.

**`MAIN`.** Les images étudiées par les notebooks 2c, 2d et 2e : celles de nos **40 modèles principaux**
(`cell == 'model'`, 250 étapes). 40 modèles × 56 images = **2 240 images**. `MAIN` laisse de côté les modèles de
l'expérience annexe et les images de Stable Diffusion de base (`name` et `none`).

## 2. Descripteurs et similarité

**Descripteur.** Un réseau de neurones déjà entraîné (par d'autres, sur beaucoup d'images) qui transforme une image en
un **vecteur** : une liste de nombres, par exemple 512 pour CLIP ViT-B/32. On ne l'entraîne pas : on s'en sert tel
quel. Deux images qui se ressemblent pour lui donnent deux vecteurs proches. Dans ce projet, « métrique » et
« descripteur » veulent dire la même chose : une façon de mesurer à quel point deux images se ressemblent.

**Similarité cosinus.** On ramène chaque vecteur à une longueur de 1, puis on fait le produit scalaire des deux
vecteurs. Le résultat est le cosinus de l'angle entre eux. Il vaut 1 si les deux vecteurs ont la même direction ; plus
il est grand, plus les deux images se ressemblent pour ce descripteur.

**Calculé une seule fois.** Le notebook 2b, sur GPU, calcule les vecteurs des 480 tableaux et des 3 808 images, et la
similarité de chaque image avec chaque tableau. Les notebooks d'analyse relisent seulement ces fichiers (section 6) :
ils n'ont pas besoin de GPU. Le notebook 3a est une exception : il génère ses propres images et recalcule cinq
descripteurs avec le code de 2b.

**Les huit descripteurs** (nom dans les fichiers, et ce qu'il regarde) :

| Nom | Réseau | Rôle |
| --- | --- | --- |
| `clip_b32` | CLIP ViT-B/32 | surtout ce que l'image montre ; celui que charge le code publié du papier |
| `clip_b16` | CLIP ViT-B/16 | idem ; celui que nomme le texte du papier |
| `dino` | DINO ViT-B/16 | l'image en général ; un descripteur du papier |
| `vit` | ViT-B/16 supervisé | l'image en général ; un descripteur du papier |
| `csd` | CSD ViT-L | le style ; pas dans le papier |
| `sscd` | SSCD | la trace d'une image précise (détection de copies) ; un descripteur du papier |
| `texture_meanstd` | statistiques de VGG19 | la texture (les touches, les motifs), sans leur position |
| `texture_gram` | matrices de Gram de VGG19 | idem, plus détaillé |

Le détail (réseaux, préparation des images, pourquoi ces huit) est dans le notebook 2b.

Depuis le 26 décembre, les analyses (2c, 2d, 2e, comme 1g et 3a) ne gardent que les cinq du rapport : `clip_b32`,
`dino`, `vit`, `sscd` (les quatre du papier) et `csd`. `clip_b16` et les deux textures étaient des essais.

## 3. Classer les tableaux et mesurer

### 3.1. Le classement

Pour **une** image générée, un descripteur donne une similarité avec chacun des 480 tableaux. **Classer** les tableaux,
c'est les trier de la plus grande similarité à la plus petite. Le **rang** d'un tableau est sa place : rang 1 pour le
plus semblable. Exemple : pour une image « a bicycle » du modèle A de Monet, on regarde si les 12 tableaux du lot A de
Monet arrivent en tête.

Certaines mesures classent les 480 tableaux (Recall@10 et mAP, notebook 1g ; la provenance des 12 premiers, notebook 2e). D'autres ne classent que
les **24 tableaux du peintre de l'image** (la mesure principale et la mesure par paires) : c'est là qu'est la vraie
question du projet, puisque les 24 ont le même peintre, donc le même style.

### 3.2. Recall@10 (une mesure du papier)

La part des 12 tableaux utilisés qui sont dans les 10 premiers. Exemple : si 3 des 10 tableaux les plus semblables
sont dans le lot A de Monet, Recall@10 = 3/12 = 0,25. Au mieux 10/12 = 0,83, puisqu'il n'y a que 10 places.

Repères avec nos 480 candidats (`docs/protocol.md`) : 0,02 au hasard ; 0,42 si la métrique trouve le bon peintre mais
range ses 24 tableaux au hasard (en moyenne, la moitié des 10 premiers ont servi : 5/12). On garde Recall@10 seulement
pour comparer avec le papier (notebook 1g).

### 3.3. mAP et average precision (une mesure du papier)

Pour une image, on prend les rangs des 12 tableaux utilisés, du meilleur au moins bon : r1 < r2 < … < r12. Au k-ième
tableau utilisé, au rang r_k, la **précision** est k / r_k : la part de tableaux utilisés parmi les r_k premiers.
L'**average precision** (AP) est la moyenne de ces 12 précisions. Elle vaut 1 si les 12 tableaux utilisés sont aux 12
premiers rangs. Exemple : si le premier tableau utilisé est au rang 2, sa précision est 1/2.

Le **mAP** (*mean average precision*) est la moyenne des AP de toutes les images (ici, par peintre et par prompt, puis
sur les peintres : section 5). Le dépôt ne donne pas de repère au hasard pour le mAP.

### 3.4. La mesure principale : combien des 12 plus proches ont servi

Pour une image, on classe **seulement les 24 tableaux de son peintre** et on garde les 12 premiers. On compte combien
viennent du lot qui a servi à son modèle. Exemple : pour une image du modèle A de Monet, si 7 des 12 Monet les plus
semblables sont du lot A, la mesure vaut 7 sur 12.

- **Au hasard** : 6 sur 12 (50 %) ;
- **parfait** : 12 sur 12 (100 %).

Pourquoi 12 : c'est la taille d'un lot. Ce seul nombre donne aussi le tableau à quatre cases de `docs/experiments.md`.
Si k des 12 premiers ont servi : k vrais positifs, 12 − k faux positifs ; parmi les 12 derniers, 12 − k faux négatifs
et k vrais négatifs.

Le notebook 2c l'écrit comme une part (0,5 au hasard) ; multipliée par 12, elle donne le nombre sur 12. Les notebooks
3b, 3c et 3a l'appellent `top12` ou `used_among_12`.

### 3.5. La mesure par paires et l'effet de l'entraînement

**La mesure par paires.** On ne regarde encore que les 24 tableaux du peintre. On forme toutes les paires (un tableau
utilisé, un tableau non utilisé) : 12 × 12 = **144 paires**. On compte la part des paires où le tableau utilisé est
plus semblable (une égalité compte pour moitié). C'est la probabilité qu'un tableau utilisé soit classé avant un
tableau non utilisé :
- 0,5 : la métrique ne distingue pas les deux lots ;
- 1 : elle classe toujours le tableau utilisé avant.

En statistique, c'est l'aire sous la courbe ROC (AUC) : d'où les noms `auc`, `auc_sets`, `auc_subset` dans le code.
Elle regarde les 24 rangs, alors que la mesure principale ne regarde que la coupure à 12. Le notebook 2d applique la
même idée à d'autres groupes de tableaux (ses « cases »).

**L'effet de l'entraînement.** Supposons que, par hasard, le lot A de Monet contienne ses tableaux les plus
« typiques ». Toute image de Monet, même du modèle B, classerait alors plutôt le lot A en tête, sans que
l'entraînement y soit pour rien. On compare donc les deux modèles :
- `a` : la part « lot A avant lot B » pour les images des modèles A ;
- `b` : la même part pour les images des modèles B ;
- **effet = a − b**. Il vaut 0 si la métrique ne voit pas quel lot a servi. Une préférence pour un lot qui ne vient
  pas de l'entraînement fait monter `a` et `b` de la même façon, et la différence l'annule.

La part « utilisé avant non utilisé » s'écrit alors (a + (1 − b)) / 2 = 0,5 + effet / 2 : elle dit la même chose sur
une autre échelle. Le notebook 2c fait la même chose avec la part du lot A parmi les 12 premiers, à la place de la
mesure par paires.

### 3.6. Les repères au hasard

| Mesure | Au hasard | Parfait |
| --- | --- | --- |
| Recall@10 (480 candidats) | 0,02 (0,42 si seul le peintre est trouvé) | 0,83 |
| mAP | non donné dans le dépôt | 1 |
| Mesure principale | 6 sur 12 (0,5) | 12 sur 12 |
| Mesure par paires | 0,5 | 1 |
| Effet de l'entraînement | 0 | 1 (a = 1 et b = 0) |
| Niveau du peintre | 0,05 | 1 |
| Notebook 2e : tableaux utilisés parmi les 12 premiers des 480 | 12 × 12 / 480 = 0,3 | 12 |

## 4. Sujets présents et absents

**Le sujet d'un tableau** est son genre WikiArt (`landscape`, `portrait`…). Ces étiquettes sont imparfaites
(`docs/protocol.md`) : un portrait peut avoir un paysage en fond, une œuvre peut être mal étiquetée.

**Le statut d'un sujet chez un peintre**, d'après le genre de ses 24 tableaux (`docs/protocol.md`) :
- **présent** (`present`) : chacun des deux lots a **au moins 2** tableaux de ce genre ;
- **absent** (`absent`) : **aucun** des 24 tableaux n'est de ce genre ;
- **incertain** (`unclear`) : les autres cas ;

Exemples : 3 paysages dans le lot A et 2 dans le lot B : paysage présent. Aucun paysage : absent. 1 paysage dans le lot
A et 4 dans le lot B : incertain. Le dépôt ne dit pas pourquoi le seuil est 2.

Le tableau `STATUS` qui les calculait a été retiré des notebooks 2c et 2e le 26 décembre : il ne servait qu'à séparer
sujets et objets, et ces notebooks n'utilisent plus que les 6 prompts de sujet.

**Pourquoi c'est important : le piège du sujet.** Une image générée peut ressembler à un tableau pour deux raisons :
- elle **montre la même chose** (le sujet, qui vient du prompt) ;
- elle est **peinte de la même manière** (le style, qui vient de l'entraînement).

Seule la seconde dit quelque chose de l'entraînement. Une métrique qui réagit au sujet classera en tête un tableau qui
montre le sujet du prompt, même s'il n'a pas servi. Exemple (notebook 2d, prompts de sujets) : CLIP B/32 classe un
tableau **non utilisé** du peintre qui montre le sujet du prompt avant un tableau **utilisé** qui montre autre chose
avec une probabilité de 0,76 ; SSCD, 0,53 seulement (intervalle [0,47, 0,58], qui contient 0,5). Un sujet absent ne favorise ni le lot A ni le lot B, puisque aucun des 24 tableaux
ne le montre ; les objets vont plus loin : aucun des 480 tableaux ne les montre (notebook 2a).

## 5. Les intervalles : le bootstrap

**Pourquoi un intervalle.** Nos résultats reposent sur 20 peintres et quelques prompts (les 6 prompts de sujet dans 2c, 2d et
2e). Avec d'autres peintres ou d'autres
prompts, on aurait trouvé un chiffre un peu différent. L'**intervalle de confiance à 95 %** dit de combien.

### 5.1. D'abord, un seul chiffre

1. Chaque mesure est calculée **image par image**.
2. La fonction `table` range ces valeurs dans un tableau de **20 lignes (les peintres) × 14 colonnes (les prompts)** ; dans 2c, 2d et 2e, il est ensuite réduit
   aux 6 colonnes des sujets.
   Chaque case est la moyenne des images de ce peintre et de ce prompt. Exemple : la case (Monet, `s_landscape`) pour
   les images des modèles A est la moyenne des 4 images « a landscape painting » du modèle A de Monet. Une case sans
   image vaut `NaN` (« pas de valeur ») et elle est ignorée.
3. La fonction `mean_pq` fait la moyenne sur les **prompts** pour chaque peintre, puis la moyenne de ces 20 moyennes.
   Chaque peintre pèse autant que les autres ; pour un peintre, chaque prompt pèse autant que les autres.

### 5.2. Le bootstrap

On rejoue le calcul sur des échantillons imaginaires fabriqués à partir du nôtre :
1. on tire au sort **20 peintres parmi nos 20, avec remise** : certains sortent deux fois, d'autres pas du tout ;
2. pour chaque peintre tiré, on tire de même **autant de prompts qu'il y en a dans l'analyse, parmi eux**, avec remise
   (depuis le 26 décembre, les notebooks 2c, 2d et 2e n'utilisent que les 6 prompts de sujet : 6 parmi 6) ;
3. on recalcule le chiffre (`mean_pq`) sur ce tableau tiré au sort.

On recommence **2 000 fois** (`B = 2000`). L'intervalle va du **2,5e au 97,5e centile** des 2 000 chiffres : il contient
les 95 % du milieu. Un résultat s'écrit `estimation [bas, haut]`, par exemple `0.539 [0.530, 0.549]` (fonction `fmt`).

**Comment lire.** Si l'intervalle ne contient pas la valeur du hasard (par exemple 0,5), l'écart au hasard ne
s'explique pas par les peintres et les prompts qu'on a eu la chance de prendre.

**Pourquoi les peintres, puis les prompts.** Nos images ne sont pas des essais indépendants : les 56 images d'un même
modèle viennent du même peintre et des mêmes 14 prompts, et se ressemblent entre elles. Si on tirait les images une par
une, l'intervalle serait trop étroit, comme si on avait beaucoup plus de données qu'en réalité. On tire donc ce qui
varie vraiment : les peintres (on aurait pu en choisir d'autres), puis les prompts (on aurait pu en écrire d'autres).
Ce choix est fixé dans le protocole (`docs/protocol.md`).

**Pourquoi 2 000 tirages.** Les bornes laissent 2,5 % des résultats de chaque côté, soit les 50 plus extrêmes de
chaque côté sur 2 000. Avec beaucoup moins de tirages, ces bornes changeraient nettement d'une graine à l'autre ; à
partir de 1 000 tirages, c'est la pratique courante pour ce type d'intervalle.

### 5.3. La graine et les mêmes tirages partout

**La graine 20261221.** Le générateur de hasard (`RNG`) part d'une graine fixe, 20261221 : la date du 21 décembre 2026.
N'importe quelle valeur fixe convient ; l'important est qu'elle ne change pas. Relancer un notebook redonne exactement
les mêmes intervalles.

**Les mêmes tirages pour tous les tableaux de même forme.** La fonction `resample` fait les tirages la première fois
qu'elle voit un tableau d'une forme donnée (par exemple 20 × 14), les garde dans `_DRAWS`, puis réutilise exactement
les mêmes pour tous les tableaux de cette forme. Un tableau d'une autre forme (par exemple 10 × 14, les seuls peintres
célèbres, notebook 2c) reçoit ses propres tirages, faits la première fois qu'il apparaît.

**Les différences, tirage par tirage.** `est(f, *Ms)` applique `f` aux vrais tableaux (l'estimation), puis aux 2 000
tirages (l'intervalle). Avec `est(diff, P, O)`, les deux tableaux `P` et `O` sont tirés avec les mêmes peintres et les
mêmes prompts à chaque tirage : la différence est calculée tirage par tirage, on compare toujours les mêmes choses. Si
l'intervalle de la différence ne contient pas 0, la différence est nette.

**D'un notebook à l'autre.** Les notebooks 1g, 2c, 2d et 2e contiennent la même ligne
(`B, RNG, _DRAWS = 2000, np.random.default_rng(20261221), {}`). Quand le premier tableau rééchantillonné a la même
forme, ils font les mêmes tirages. Attention : ajouter un tirage au hasard avec `RNG` avant les calculs changerait les
intervalles.

### 5.4. La version simplifiée de 3b, 3c et 3a

Ces trois notebooks ne passent pas par le tableau peintre × prompt. Ils font la moyenne par peintre (sur ses deux
modèles), puis tirent **seulement les peintres**, 2 000 fois, avec remise : 5 peintres parmi 5 dans le pilote de 3b,
20 parmi 20 dans 3c et 3a. Leurs graines sont 20261222 (3b, 3c) et 20261223 (3a). Le notebook 3c n'a pas de prompt (il
mesure une perte sur les tableaux eux-mêmes) et 3a n'en a qu'un ; 3b a les 14 prompts, et la raison de ne tirer que les
peintres n'y est pas écrite. Le dépôt ne dit pas non plus pourquoi les graines changent.

## 6. Les fichiers communs

### 6.1. Ce que produit le notebook 2b

La sortie du notebook 2b (Kaggle `DL_06_extract_features`) contient :

| Fichier | Contenu | Lu par |
| --- | --- | --- |
| `index_paintings.csv` | les 480 tableaux, un par ligne (peintre, lot, fichier, genre et style WikiArt, groupe, notoriété…) | 1g, 2c, 2d, 2e, 3b |
| `index_generated.csv` | les 3 808 images, une par ligne (famille `cell`, modèle `tag`, peintre, lot, `steps`, prompt `pid`, numéro `rep`, fichier…) | 1g, 2c, 2d, 2e, 3b |
| `sims/<descripteur>_generated_x_paintings.npy` | un tableau de 3 808 lignes (les images) × 480 colonnes (les tableaux) : la similarité de chaque image avec chaque tableau | 1g, 2c, 2d, 2e, 3b |
| `sims/<descripteur>_paintings_x_paintings.npy` | un tableau 480 × 480 : la similarité des tableaux entre eux | aucun notebook d'analyse (publié par `public_dataset`) |
| `feats/<descripteur>_paintings.npy`, `feats/<descripteur>_generated.npy` | les vecteurs eux-mêmes (pas de `_generated` pour `texture_gram`, trop gros) | 1g |
| `report.csv` | pour chaque descripteur : réussi ou non, dimension, durée | (copié par `public_dataset`) |

**L'ordre des lignes compte.** Les fichiers `.npy` ne contiennent que des nombres. La ligne `i` d'un fichier de
similarités est l'image de la ligne `i` de `index_generated.csv` ; la colonne `j` est le tableau de la ligne `j` de
`index_paintings.csv`. Les tableaux sont rangés par peintre, puis par lot, puis par fichier : les lignes 0 à 11 sont le
lot A de Caillebotte (le premier peintre par ordre alphabétique), les lignes 12 à 23 son lot B, puis vient Cassatt, etc.

### 6.2. Comment les notebooks les retrouvent

Sur Kaggle, la sortie d'un notebook ajouté comme donnée se trouve quelque part sous `/kaggle/input/`. Le code cherche
le fichier `index_generated.csv` dans tous les sous-dossiers et prend le dossier qui le contient :

```python
SIMDIR = os.path.dirname(sorted(glob.glob(f'{INPUT}/**/index_generated.csv', recursive=True))[0])
```

Le nom exact du dossier n'a donc pas d'importance. Puis la cellule charge `paint` (`index_paintings.csv`), `gen`
(`index_generated.csv`), `SIM[d]` (la matrice 3 808 × 480 du descripteur `d`) et `NAMES` (la liste des descripteurs,
lue dans les noms des fichiers). Exemple : `SIM['csd'][i, j]` est la similarité CSD entre l'image `i` et le tableau `j`.
Un `assert` vérifie que chaque matrice a une ligne par image et une colonne par tableau.

### 6.3. Les numéros : peintres, tableaux, images

La suite du code travaille avec des **numéros** plutôt qu'avec des noms : numpy calcule ainsi sur des tableaux entiers
d'un coup.

| Nom | Ce que c'est |
| --- | --- |
| `PAINTERS`, `NP` | les 20 peintres, dans l'ordre de `paint` ; `NP = 20`. Le peintre numéro `i` est `PAINTERS[i]` |
| `p_of_painting` | pour chacun des 480 tableaux, le numéro de son peintre |
| `IDX[i, 'A']`, `IDX[i, 'B']` | les numéros de colonne (dans `SIM`) des 12 tableaux du lot A et du lot B du peintre `i` |
| `GENRES` | les 6 genres WikiArt des sujets, dans un ordre fixe |
| `PIDS`, `NQ` | les 14 prompts : les 6 sujets dans l'ordre de `GENRES`, puis les 8 objets par ordre alphabétique ; `NQ = 14` |
| `q_of_image` | pour chaque image générée, le numéro de son prompt |
| `p_of_image` | pour chaque image générée, le numéro de son peintre ; −1 pour les images `none`, qui n'ont pas de peintre |
| `cell`, `lot`, `steps` | les colonnes du même nom de `gen`. `steps` vaut 0 pour Stable Diffusion de base (pas d'entraînement) |
| `IS_SUBJECT` | pour chacun des 14 prompts, vrai si c'est un sujet (`s_`) |
| `info` | le groupe et la notoriété (`famous`) de chaque peintre |
| `MAIN` | vrai pour les 2 240 images de nos 40 modèles principaux : `(cell == 'model') & (steps == 250)` |

L'ordre des peintres et des prompts est le même dans tous les notebooks qui utilisent ce code : c'est lui qui range les
tableaux peintre × prompt que le bootstrap tire au sort (section 5).

### 6.4. Les petites fonctions

- `table(values, mask)` : le tableau 20 × 14 des moyennes par peintre et par prompt (section 5.1) ;
- `mean_pq`, `resample`, `est` : le bootstrap (section 5) ;
- `ident` (la moyenne telle quelle) et `diff` (la différence de deux moyennes) : les deux fonctions `f` les plus
  utilisées avec `est` ;
- `fmt` : écrit un résultat sous la forme `estimation [bas, haut]` ;
- `keep(M, cond)` : garde les cases où `cond` est vrai et met `NaN` ailleurs (pour ne garder que les sujets, par
  exemple) ;
- `show(df, name)` : enregistre un tableau de résultats dans `tables/<name>.csv` et l'affiche.

Tous les notebooks n'ont pas toutes ces fonctions : chacun garde seulement celles dont il se sert.
