#!/bin/bash
while read ip
do
  echo "IP lue depuis le fichier : $ip"
done < ips.txt
