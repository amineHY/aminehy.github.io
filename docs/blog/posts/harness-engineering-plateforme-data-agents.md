---
title: "Harness engineering : rendre une plateforme data prête pour les agents IA"
description: "Retour d'expérience : contexte, skills, hooks, gates et métadonnées gouvernées pour faire travailler Claude Code et Copilot sur une plateforme Databricks."
date: 2026-12-07
draft: true
slug: harness-engineering-plateforme-data-agents
categories:
  - AI Engineering
tags:
  - Claude Code
  - GitHub Copilot
  - Agentic Engineering
  - Databricks
  - AI-DLC
---

# Harness engineering : rendre une plateforme data prête pour les agents IA

*Par Amine Hadj-Youcef*

Un agent de code comme Claude Code ou GitHub Copilot CLI est aussi bon que l'environnement dans lequel il travaille. Sur une plateforme data de plusieurs dizaines de dépôts, le modèle n'est presque jamais le facteur limitant : ce qui fait la différence, c'est le **harness**, c'est-à-dire tout ce qui entoure l'agent pour lui donner le bon contexte, les bons outils et des limites claires.

Cet article complète le guide [AI-DLC](ai-dlc-copilot-cli-claude-code-guide.md) avec un retour d'expérience concret sur une plateforme Databricks d'entreprise.

<!-- more -->

![Les cinq couches du harness : contexte, capacités, garde-fous, gates et preuves](../../assets/images/agent-harness.svg){ loading=lazy }

## 1. Le problème : un agent seul ne connaît pas votre plateforme

Sur une plateforme data, une tâche simple en apparence (« ajoute une table silver ») touche souvent plusieurs dépôts : le framework d'ingestion, le projet de la plateforme, les modules Terraform, la CI et la documentation. Sans aide, un agent :

- ne sait pas quel dépôt possède quel objet ;
- réinvente des conventions qui existent déjà ;
- peut lancer une commande qui modifie l'infrastructure hors de Terraform ;
- s'arrête avec un « c'est fait » sans preuve vérifiable.

Le harness répond à ces quatre problèmes, couche par couche.

## 2. Couche 1 : le contexte

- **Instructions générées depuis une seule source.** Un fichier central produit les `AGENTS.md` et `CLAUDE.md` de chaque dépôt. Une règle modifiée une fois est appliquée partout, pour Claude Code comme pour Copilot.
- **Une carte des dépôts lisible par une machine.** Un simple fichier JSON décrit chaque dépôt : chemin, rôle, groupe et objectif. La règle est claire : l'agent lit la carte, il ne devine jamais un chemin.
- **Mémoire et handoffs.** Chaque session se termine par une note de passation : ce qui est fait, ce qui bloque, la suite. La session suivante repart de cette note, pas d'un historique de conversation saturé.

!!! tip "Garder les instructions courtes"
    Les instructions ne doivent contenir que ce que l'agent ne peut pas déduire du code. Tout ce qui est dérivable (structure, commandes déjà dans le README) coûte des tokens et vieillit mal.

## 3. Couche 2 : les capacités

- **Des skills par tâche récurrente.** Ajouter une table bronze ou silver, déclarer un schéma en Terraform, créer un ticket, écrire une description de PR : chaque tâche répétée devient un skill documenté, avec un script d'aide quand c'est utile.
- **Des subagents choisis selon le coût.** Les recherches lourdes en lecture seule partent vers un petit modèle rapide. Le modèle le plus puissant reste réservé aux plans, aux revues et au débogage difficile.
- **Des outils MCP.** L'agent lit et met à jour Jira et Confluence directement, sans copier-coller.

## 4. Couche 3 : les garde-fous

Trois niveaux, du plus faible au plus fort :

1. **Les instructions** : utiles, mais ce ne sont pas une frontière de sécurité.
2. **Les hooks** : des scripts exécutés avant et après chaque commande ou modification. Ils bloquent par exemple un commit sur la branche principale, une attente active inutile ou une commande dangereuse.
3. **La plateforme** : protection des branches, revue obligatoire, déploiement en production uniquement depuis un tag validé.

!!! warning "Ne jamais contourner l'infrastructure as code"
    Sur une plateforme data, la règle la plus importante pour un agent est simple : aucune écriture directe dans Unity Catalog ou dans le cloud par CLI, SQL ou API. Tout passe par le Terraform du dépôt propriétaire.

## 5. Couche 4 : les gates de validation

Un agent ne livre rien qui n'a pas passé les mêmes contrôles qu'un ingénieur : lint, tests, `terraform plan`, puis la CI. Une erreur qui revient trois fois arrête la boucle et remonte à un humain.

## 6. Couche 5 : les preuves

Chaque tâche se termine par une pull request qui contient la preuve : fichiers modifiés, contrôles exécutés avec leur résultat, actions restantes. Les journaux de la CI servent de piste d'audit. C'est ce qui permet de passer de l'assistance à l'**autonomie supervisée** : l'agent enchaîne les étapes, l'humain valide ce qui part en production.

## 7. Rendre les données prêtes pour l'IA

Le harness aide les agents qui **construisent** la plateforme. Mais les assistants qui **utilisent** les données, comme Databricks Genie ou Agent Bricks, ont besoin d'autre chose : des données compréhensibles.

- **Des métadonnées comme du code.** Les descriptions de tables et de colonnes, l'ownership et les tags vivent dans le dépôt et sont revus en pull request, comme le reste.
- **Un agent qui documente.** Un skill dédié rédige les descriptions Unity Catalog selon un modèle standard, et un agent auditeur vérifie leur qualité.
- **Le lineage de bout en bout.** Un assistant peut expliquer d'où vient une donnée et ce qu'un changement va impacter.
- **Les mêmes droits pour tous.** Les assistants passent par Unity Catalog : ils voient ce que l'utilisateur a le droit de voir, rien de plus.

Une donnée bien documentée et gouvernée sert deux fois : aux équipes et aux assistants IA.

## Conclusion : le harness est un produit

Le harness n'est pas un fichier de configuration écrit une fois. Il évolue comme un produit : chaque tâche répétée devient un skill, chaque erreur d'agent devient une règle ou un hook, chaque session laisse une note pour la suivante. C'est ce travail continu qui rend les agents fiables sur une vraie plateforme.
