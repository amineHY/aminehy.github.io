---
title: "Rendre une plateforme data AI-ready : gouvernance, garde-fous et monitoring pour agents LLM"
description: "Un agent LLM ne vaut que par les données qu'il consomme. Documentation et tagging du catalogue, garde-fous d'accès et mesure de la qualité des réponses : retour d'expérience sur une plateforme Databricks."
date: 2026-12-14
slug: plateforme-data-ai-ready
categories:
  - Data Architecture
tags:
  - AI-ready
  - Databricks
  - Unity Catalog
  - Gouvernance
  - Agents LLM
---

# Rendre une plateforme data AI-ready : gouvernance, garde-fous et monitoring pour agents LLM

*Par Amine Hadj-Youcef*

Un agent LLM ne vaut que par les données qu'il consomme. Branchez le meilleur modèle sur un catalogue mal documenté, sans propriétaire, sans niveau de sensibilité et sans signification métier, et vous obtiendrez des réponses fluides, plausibles — et fausses. Le travail d'architecte commence donc avant le modèle : dans le catalogue.

C'est le chantier que je mène sur une plateforme Databricks en production : rendre les données **AI-ready**, c'est-à-dire utilisables par des assistants et des agents en toute sécurité, avec la même rigueur que pour un consommateur humain.

<!-- more -->

!!! abstract "En bref"

    - **AI-ready** : des données documentées, taguées et gouvernées, qu'un agent peut interpréter sans deviner.
    - **Garde-fous** : les mêmes règles d'accès pour les humains et pour les agents, appliquées par la plateforme.
    - **Monitoring** : mesurer la qualité des réponses et les coûts, pas seulement la couverture documentaire.

## 1. Ce que « documenté » veut dire concrètement

Documenter une table pour un humain tolère l'implicite. Documenter pour un agent ne le tolère pas. Pour chaque table exposée, le catalogue doit répondre sans ambiguïté :

- **Qui en est propriétaire**, et qui contacter quand un chiffre semble faux.
- **Ce que chaque colonne signifie** en langage métier, avec ses unités et ses valeurs possibles.
- **Le niveau de sensibilité** des données, pour décider qui — humain ou agent — peut les lire.
- **La fraîcheur attendue** : à quelle heure la donnée est-elle censée être à jour, et que faire si elle ne l'est pas.

Dans Unity Catalog, cela se traduit par des descriptions de tables et de colonnes, des tags de classification et de domaine, et une lignée (lineage) qui permet de remonter de la réponse de l'agent jusqu'à la source.

## 2. Les métadonnées comme du code

La documentation qui vit dans une interface web meurt dans l'interface web. Nous traitons les métadonnées comme du code : descriptions et tags versionnés dans le dépôt, relus en pull request, déployés par la CI/CD avec les mêmes quality gates que les pipelines.

Résultat : documenter n'est plus une tâche de fin de projet que l'on repousse, c'est une condition de livraison. Une nouvelle source n'est pas « terminée » tant que son contrat de données — schéma, propriétaire, sensibilité, signification — n'est pas revu et mergé.

## 3. Les mêmes garde-fous pour les humains et les agents

Un agent qui interroge la plateforme doit hériter exactement des droits de l'utilisateur qu'il assiste, jamais davantage. Concrètement :

- des **grants** fins dans Unity Catalog, par domaine et par niveau de sensibilité ;
- des **vues masquées** pour les colonnes sensibles, plutôt que des copies nettoyées à la main ;
- une **traçabilité** complète : quelle question, quelles tables lues, quelle réponse produite.

C'est le même principe que pour le développement assisté par agents : l'autonomie augmente seulement lorsque les validations sont solides.

## 4. Mesurer la qualité des réponses, pas seulement la couverture

Le piège classique : piloter le pourcentage de tables documentées et s'en féliciter. La métrique qui compte est la qualité des réponses que les assistants produisent à partir de ces données.

Nous suivons donc, en plus de la couverture documentaire :

- le taux de réponses jugées correctes sur un jeu de questions de référence métier ;
- les tables les plus interrogées par les agents, pour prioriser l'effort de documentation là où il sert ;
- les coûts d'inférence par domaine, pour détecter les usages qui dérapent.

## Conclusion

Rendre une plateforme AI-ready n'est pas un projet d'IA, c'est un projet de gouvernance des données mené avec les standards de l'ingénierie logicielle : métadonnées versionnées, revues, garde-fous appliqués par la plateforme et qualité mesurée. Le modèle viendra ensuite — et il trouvera des données à la hauteur.
