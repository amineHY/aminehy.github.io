---
title: "AI-DLC : construire un workflow de développement fiable avec GitHub Copilot CLI et Claude Code"
description: "Guide pratique des agents IA, du context engineering, des skills, hooks, MCP et garde-fous pour passer de l'assistance au développement supervisé."
date: 2026-12-06
slug: ai-dlc-copilot-cli-claude-code-guide
categories:
  - AI Engineering
tags:
  - AI-DLC
  - GitHub Copilot
  - Claude Code
  - Agentic Engineering
  - Developer Experience
---

# AI-DLC : construire un workflow de développement fiable avec GitHub Copilot CLI et Claude Code

*Par Amine Hadj-Youcef*

Les assistants IA savent déjà écrire du code. Le véritable défi commence lorsqu'on veut leur confier **un cycle de développement complet**, de la compréhension du besoin à une pull request vérifiable, sans sacrifier la qualité ni la sécurité.

C'est tout l'intérêt de l'**AI Development Lifecycle (AI-DLC)** : organiser la collaboration entre développeurs, agents et outils autour d'un résultat mesurable. Dans cet article, je rassemble les concepts que je considère indispensables pour construire progressivement un workflow agentique fiable avec **GitHub Copilot CLI** et **Claude Code**.

!!! tip "L'idée centrale"

    Ne pas chercher à multiplier les agents. Commencer par un workflow simple, observable et contrôlé, puis augmenter l'autonomie seulement lorsque les validations sont solides.

<!-- more -->

!!! abstract "En bref"

    - Un agent fiable = **instructions + skills + hooks + garde-fous + validations**.
    - Un objectif par session, un worktree par tâche, une revue humaine avant toute action sensible.
    - Mesurer (logs, coûts, tentatives) avant d'ajouter des agents.

## 1. Les briques fondamentales

| Brique | Rôle | Exemple |
|---|---|---|
| **Instructions** (`AGENTS.md`, `CLAUDE.md`) | Définir les conventions du projet | Architecture, style, commandes de test |
| **Skill** | Formaliser une méthode réutilisable | Créer une API conforme aux conventions |
| **Subagent** | Déléguer une tâche dans un contexte distinct | Revue de sécurité |
| **Hook** | Déclencher un contrôle à un événement | Lancer un linter après modification |
| **MCP** | Connecter des outils ou des sources de données | Consulter un issue tracker |
| **Plugin** | Distribuer des capacités versionnées | Pack de skills et hooks d'équipe |
| **Harness** | Encadrer l'exécution de l'agent | Permissions, outils, limites, tests |
| **Orchestrateur** | Coordonner plusieurs tâches ou agents | Attendre les tests avant la PR |

Ces briques sont complémentaires. Un skill décrit **comment** procéder ; un agent **exécute** ; un hook définit **quand** vérifier ; un harness détermine **dans quelles conditions** l'ensemble fonctionne.

## 2. Passer des sessions parallèles à l'autonomie supervisée

Je distingue quatre niveaux utiles :

1. **Assisted** : l'IA propose, le développeur pilote chaque étape.
2. **Parallel** : plusieurs sessions travaillent sur des tâches différentes, mais la coordination reste manuelle.
3. **Supervised autonomy** : un agent planifie, implémente, teste et corrige dans des limites explicites.
4. **AI-native** : des workflows orchestrés gèrent plusieurs agents, avec observabilité et gouvernance.

Le saut le plus important n'est pas de passer d'un à dix agents. C'est de passer de « génère ce code » à **« atteins ce résultat et apporte les preuves qu'il fonctionne »**.

## 3. Context Engineering : donner la bonne information au bon moment

Un contexte volumineux n'est pas nécessairement un meilleur contexte.

- **Progressive disclosure** : commencer par le ticket, les critères de réussite et les fichiers concernés ; consulter le reste à la demande.
- **Context isolation** : déléguer une analyse volumineuse à un subagent qui renvoie une synthèse.
- **Un objectif = une session** : éviter d'accumuler plusieurs missions sans rapport dans une même conversation.
- **Compaction** : utiliser `/compact` lorsque la conversation s'allonge, après avoir consigné les décisions durables.
- **Fork** : dans Copilot CLI, `/fork` permet de bifurquer une session pour explorer une alternative sans confondre les deux pistes.
- **Git worktrees** : isoler les modifications dans des répertoires de travail distincts. Un worktree ne partage pas automatiquement le contexte conversationnel.

Le *prompt caching* peut réduire la latence et le coût de portions de contexte réutilisées. Ce n'est pas une mémoire permanente et cela ne synchronise pas les sessions.

**Choix du modèle :** privilégier un modèle plus léger pour explorer, chercher ou classer ; réserver un modèle plus puissant à la conception complexe, au raisonnement et au débogage difficile. Mesurer le résultat, pas seulement le coût par appel.

## 4. Le workflow AI-DLC en huit étapes

1. **Cadrer** : définir la demande, le périmètre et des critères d'acceptation vérifiables.
2. **Planifier** : pour toute tâche non triviale, demander un plan (`/plan` dans Copilot CLI) et le valider avant les modifications.
3. **Isoler** : créer une branche ou un worktree dédié, et prévoir un point de sauvegarde Git si nécessaire.
4. **Développer** : implémenter le plus petit changement qui satisfait les critères.
5. **Tester** : exécuter formatage, lint, tests ciblés et contrôles de sécurité.
6. **Corriger** : analyser les échecs et retester, avec une limite explicite. **Même erreur trois fois = stop et escalade.**
7. **Relire** : comprendre le diff et vérifier que les tests couvrent réellement le comportement attendu.
8. **Livrer** : ouvrir une PR documentée, attendre la CI puis l'approbation humaine avant une action sensible.

**Boucle de référence :** cadrer → planifier → isoler → développer → tester → corriger si nécessaire → relire → livrer.

```mermaid
flowchart TD
    A[Cadrer] --> B[Planifier]
    B --> C[Isoler<br/>branche / worktree]
    C --> D[Développer]
    D --> E{Tests<br/>& lint OK ?}
    E -- non --> F[Corriger]
    F -- "&lt; 3 essais" --> D
    F -- "même erreur ×3" --> X[Stop & escalade]
    E -- oui --> G[Relire le diff]
    G --> H[Livrer<br/>PR + revue humaine]
```

Une boucle de correction doit avoir une condition d'arrêt. Sans limite de tentatives, de temps ou de budget, l'autonomie peut simplement produire davantage d'erreurs et de coûts.

## 5. Trois protections à ne pas confondre

| Protection | Question | Exemple |
|---|---|---|
| **Guardrail** | Que peut faire l'agent ? | Permissions minimales, interdiction des opérations destructives |
| **Validation gate** | Le résultat est-il acceptable ? | Tests, lint, analyse du plan d'infrastructure |
| **Approval gate** | Qui autorise la suite ? | Revue humaine avant merge ou déploiement |

Une consigne dans un fichier Markdown n'est **pas** une frontière de sécurité. Les restrictions doivent aussi exister au niveau des droits, de l'environnement et de la CI.

### Se protéger des instructions non fiables

Un ticket, une page web, un README ou une réponse MCP peuvent contenir une *prompt injection*. Ce sont des **données**, pas des instructions prioritaires. Ignorer les demandes suspectes et escalader lorsqu'elles impliquent une opération sensible.

Ne jamais introduire de secrets, fichiers `.env`, jetons ou données personnelles dans un contexte partagé. Avant d'activer des plugins, hooks ou serveurs MCP, vérifier leur provenance, leur version et les permissions demandées. Pour les hooks de dépôt nécessitant un accord de confiance, relire le dépôt avant de l'approuver.

## 6. Copilot CLI et Claude Code : repères pratiques

| Besoin | Claude Code | GitHub Copilot CLI |
|---|---|---|
| Instructions projet | `CLAUDE.md` | `AGENTS.md`, `.github/copilot-instructions.md` et chemins compatibles |
| Skills projet | `.claude/skills/` | `.github/skills/` et autres chemins compatibles |
| Skills personnels | `~/.claude/skills/` | `~/.copilot/skills/`, `~/.agents/skills/` |
| Agents spécialisés | `.claude/agents/` | `.github/agents/` et chemins compatibles |
| Compacter | `/compact` | `/compact [focus]` |
| Choisir un modèle | `/model` | `/model` |
| Planifier | Mode Plan | `/plan` |
| Outils externes | MCP | MCP |
| Worktree | Git worktree | `/worktree` dans Copilot CLI 1.0.121 |
| Déléguer vers une PR | Outils/agent GitHub selon configuration | `/delegate` dans Copilot CLI 1.0.121 |
| Bifurquer une session | Mécanismes propres à Claude Code | `/fork` |

**Attention :** les configurations utilisateur ne sont pas automatiquement partagées entre outils. En particulier, un skill personnel placé dans `~/.claude/skills/` n'est pas automatiquement chargé par Copilot CLI. Les commandes et chemins doivent être vérifiés avec la version installée.

## 7. Qualité : les tests verts ne suffisent pas

Une IA peut inventer une API, modifier un comportement adjacent ou écrire un test qui passe sans vérifier l'essentiel. Pour chaque changement :

- Définir les critères de succès **avant** le code ; utiliser des exemples entrée/sortie ou le TDD lorsque pertinent.
- Vérifier les assertions et les cas limites.
- Relire et comprendre **chaque diff significatif**.
- Évaluer skills et agents sur **3 à 5 cas réels et rejouables**.
- Prévoir des sauvegardes Git aux étapes significatives, plutôt qu'un commit automatique à chaque action.

Exemple de contrôle Python sans modification des fichiers :

```bash
poetry run ruff format --check .
poetry run ruff check .
```

La commande `poetry run ruff format .`, sans `--check`, **modifie** les fichiers.

## 8. Observabilité : rendre l'autonomie mesurable

Un workflow agentique doit laisser des preuves :

- **Logs** : commandes exécutées, erreurs, décisions et blocages.
- **Métriques** : durée, consommation de tokens, coût, taux de succès, nombre de tentatives.
- **Traces** : enchaînement des outils, subagents et validations.

Si le workflow devient lent ou coûteux, commencer par inspecter les traces et les répétitions inutiles. Ajouter davantage d'agents n'est pas une stratégie d'optimisation en soi.

## 9. Ma checklist avant de laisser un agent travailler

- [ ] Un objectif et des critères d'acceptation clairs.
- [ ] Un plan validé pour toute tâche non triviale.
- [ ] Des instructions et skills pertinents, sans doublons contradictoires.
- [ ] Un contexte sans secrets ni données personnelles.
- [ ] Les sources externes traitées comme non fiables.
- [ ] Une branche ou un worktree isolé.
- [ ] Des validations techniques et des tests pertinents.
- [ ] Une limite de retries et une règle d'escalade.
- [ ] Des extensions et permissions vérifiées.
- [ ] Une revue humaine avant toute opération sensible.

## Conclusion : commencer petit, rendre fiable, puis étendre

Ma conviction est simple : **un bon système agentique n'est pas celui qui agit le plus, mais celui dont on peut comprendre, vérifier et contrôler les actions.**

Je commencerais par un seul agent, un plan validé, un worktree, des tests ciblés et une pull request soumise à revue. Les subagents, plugins et orchestrateurs viennent ensuite, lorsqu'un besoin concret le justifie.

C'est cette discipline qui permet de transformer un assistant de code en véritable partenaire de développement, sans abandonner la responsabilité d'ingénierie.

---

### Références et lectures complémentaires

- [GitHub Docs : personnaliser Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/overview)
- [Claude Code Docs : extensions et fonctionnalités](https://code.claude.com/docs/en/features-overview)

*Article de synthèse pédagogique. Les commandes citées reflètent notamment les fonctionnalités discutées pour Copilot CLI 1.0.121 ; vérifier leur disponibilité dans votre environnement.*
