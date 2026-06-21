#!/bin/bash
ip="8.8.8.8"
if ping -c 1 -W 1 $ip > /dev/null 2>&1
then
  echo "$ip est ACCESSIBLE"
else
  echo "$ip est INACCESSIBLE"
fi
