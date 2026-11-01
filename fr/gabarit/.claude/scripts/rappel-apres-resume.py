# -*- coding: utf-8 -*-
"""
Hook SessionStart (matcher « compact ») : juste après un résumé de la conversation,
rappeler à l'IA de vérifier que les décisions de la séance sont au carnet.

Pourquoi : le résumé automatique peut effacer une décision, un chemin ou une précision
avant qu'ils aient été consignés. Le stdout d'un hook SessionStart est ajouté au
contexte du modèle (doc officielle des hooks) ; celui d'un hook PreCompact ne l'est pas.

Ne bloque jamais : en cas d'erreur, rend la main en le disant.
"""
import sys

MESSAGE = (
    "La conversation vient d'être résumée. Avant de continuer : relis le résumé et vérifie "
    "que chaque décision, précision ou correction de cette séance est bien au "
    "CARNET-DE-BORD.md (entrée datée) et dans la fiche concernée (AGENTS.md §4). "
    "Ce qui manque, consigne-le maintenant ; ce que le résumé a perdu, demande-le "
    "plutôt que de le deviner."
)

try:
    sys.stdout.reconfigure(encoding="utf-8")
    print(MESSAGE)
except Exception as e:  # ne jamais bloquer la séance
    print(f"rappel-apres-resume : erreur {e}", file=sys.stderr)
sys.exit(0)
