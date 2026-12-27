#!/usr/bin/env bash
# As duas artes do conflito (pedido do Nei, 27/12/2026). Codex image_gen; arquivo que existe = pula.
A=$(cd "$(dirname "$0")" && pwd)
S="Style: cinematic advertising illustration, photorealistic, 16:9 landscape, neutral white light, high contrast, black #0c0c10 and yellow #FACC15 as brand colours. Huge heavy geometric sans title (Sora ExtraBold look), perfectly spelled in Brazilian Portuguese, readable on a phone. No other text, no logos, no watermark, no recognisable real person."
um(){ n=$1; p=$2; [ -s "$A/$n.png" ] && return; d=$(mktemp -d "/tmp/arte-$n-XXXX"); cd "$d"
  timeout 500 codex exec --skip-git-repo-check -s workspace-write "Use the image_gen tool to create ONE image and save it as $d/$n.png. Do not draw it with code. $p $S" </dev/null >"$d/log" 2>&1
  [ -s "$d/$n.png" ] && cp "$d/$n.png" "$A/" && echo "ok $n" || { echo "FALHOU $n"; tail -5 "$d/log"; }; }
um 1-conflito "Split screen showing a conflict. Left half, cool blue night: a person sleeping peacefully in bed, phone off, while far behind a data centre glows. Left title: \"GRANDE SONO\". Right half, warm workshop light: a person with rolled sleeves building something with their hands at a desk with screens, sparks of activity. Right title: \"MÃO NA MASSA\". A sharp yellow diagonal divides them with a large \"X\" in the middle." &
um 2-escada "A wide staircase rising to the right, three big steps labelled \"AL5\", \"AL6\", \"AL7\". Friendly small robots are working and climbing: on AL5 one carries out tasks, on AL6 one points at an improvement on a blueprint, on AL7 one installs it, inside a glowing yellow safety rail. At the bottom left a person sleeps calmly in an armchair, night sky. Title at the top: \"VOCÊ DORME. ELA SOBE.\"" &
wait
