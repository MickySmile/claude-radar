#!/bin/bash
# .claude/hooks/garde-fou.sh
# Hook PreToolUse pour Bash, Edit, Write et WebFetch. Le code de sortie 2 bloque l'action.
# - Bash : suppressions récursives ; envois forcés ; envois vers main ou master ;
#   envois vers autre chose qu'une branche claude/.
# - Edit, Write : les règles du dépôt ne se modifient pas ; un événement ou un
#   instantané existant ne se réécrit pas.
# - WebFetch : seuls les domaines de domaines-autorises.txt se lisent.

# Sans jq, le hook ne peut rien lire : il bloque plutôt que de tout laisser passer.
command -v jq >/dev/null 2>&1 || { echo "Garde-fou inactif : jq est introuvable. Installe jq, puis relance." >&2; exit 2; }

INPUT=$(cat)
TOOL=$(printf '%s' "$INPUT" | jq -r '.tool_name // empty')
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"

bloquer() { echo "Bloqué : $1" >&2; exit 2; }

case "$TOOL" in
  Bash)
    COMMAND=$(printf '%s' "$INPUT" | jq -r '.tool_input.command // empty')
    RM_RE="(^|[^[:alnum:]_])rm[\"']?[[:space:]](.*[[:space:]])?[\"']?(-[[:alpha:]]*[rR]|--recursive)"
    PUSH_RE="(^|[^[:alnum:]_])git[\"']?[[:space:]](.*[[:space:]])?[\"']?push[\"']?([[:space:]]|\$)"
    FORCE_RE="(^|[[:space:]])(--force[[:alnum:]-]*|-[[:alpha:]]*f[[:alpha:]]*)([[:space:]=]|\$)|[[:space:]]\\+[^[:space:]]"
    MAIN_RE="(^|[[:space:]:/+\"'])(main|master)([[:space:]\"']|\$)"

    if printf '%s\n' "$COMMAND" | grep -Eq "$RM_RE"; then
      bloquer "suppression récursive interdite dans ce dépôt."
    fi
    if printf '%s\n' "$COMMAND" | grep -Eq "$PUSH_RE"; then
      printf '%s\n' "$COMMAND" | grep -Eq -- "$FORCE_RE" && bloquer "envoi forcé interdit."
      printf '%s\n' "$COMMAND" | grep -Eq "$MAIN_RE" && bloquer "main ne reçoit que des pull requests."
      printf '%s\n' "$COMMAND" | grep -q "claude/" || bloquer "seules les branches claude/ s'envoient, en les nommant."
    fi
    ;;

  Edit|Write|MultiEdit|NotebookEdit)
    FILE=$(printf '%s' "$INPUT" | jq -r '.tool_input.file_path // .tool_input.notebook_path // empty')
    [ -z "$FILE" ] && exit 0
    FILE=$(printf '%s' "$FILE" | tr '\\' '/')
    case "/$FILE/" in */../*) bloquer "chemin avec « .. » refusé." ;; esac
    case "$FILE" in
      /*|[A-Za-z]:/*) ABS="$FILE" ;;
      *) ABS="$ROOT/$FILE" ;;
    esac
    ROOT_N=$(printf '%s' "$ROOT" | tr '\\' '/')
    REL="${ABS#"$ROOT_N"/}"
    REL="${REL#./}"
    REL_MIN=$(printf '%s' "$REL" | tr 'A-Z' 'a-z')
    case "$REL_MIN" in
      claude.md|sources.yaml|.claude/*|domaine/*|playbooks/*)
        bloquer "$REL fait partie des règles du dépôt : seul Micky le modifie, à la main." ;;
      graphe/evenements/*|data/snapshots/*)
        [ -e "$ABS" ] && bloquer "$REL existe déjà : un événement ou un instantané ne se réécrit pas." ;;
    esac
    ;;

  WebFetch)
    URL=$(printf '%s' "$INPUT" | jq -r '.tool_input.url // empty')
    HOST=$(printf '%s' "$URL" | sed -E 's#^[a-zA-Z][a-zA-Z0-9+.-]*://##; s#[/?\#].*$##; s#^[^@]*@##; s#:[0-9]+$##' | tr 'A-Z' 'a-z')
    LISTE="$ROOT/.claude/hooks/domaines-autorises.txt"
    [ -f "$LISTE" ] || bloquer "liste des domaines autorisés introuvable."
    [ -n "$HOST" ] || bloquer "adresse illisible."
    grep -v '^[[:space:]]*#' "$LISTE" | tr -d '\r' | tr 'A-Z' 'a-z' | grep -Fxq -- "$HOST" \
      || bloquer "le domaine $HOST n'est pas dans la liste des sources autorisées."
    ;;
esac

exit 0
