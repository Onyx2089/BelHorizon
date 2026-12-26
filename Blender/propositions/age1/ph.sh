S="C:/Users/onyxp/AppData/Local/Temp/claude/s/279026496731/scratchpad/perlin"; B="C:/Users/onyxp/Desktop/Project/BelHorizon/Blender"
timeout 400 "/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup -P "$S/age1/photos.py" -- "$B" "$S/age1" $1 </dev/null 2>&1 | grep -E "^OBJET|^PRET|Error|Traceback|line "
for q in ${1//,/ }; do python "$S/feuille.py" "$S/age1" $q "$(case $q in panneau) echo "Panneau de l'accueil";; banquette) echo Banquette;; plante) echo Plante;; decor) echo "Décor des murs";; esac)" 2>&1 | tail -1; done
