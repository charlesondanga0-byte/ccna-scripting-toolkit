#!/bin/bash
rapport="rapport.txt"
echo "=== Scan réseau démarré ===" | tee $rapport
while read ip
do
  if ping -c 1 -W 1 $ip > /dev/null 2>&1
  then
    echo "[OK]  $ip est ACCESSIBLE" | tee -a $rapport
  else
    echo "[KO]  $ip est INACCESSIBLE" | tee -a $rapport
  fi
done < ips.txt
echo "=== Scan terminé ===" | tee -a $rapport
