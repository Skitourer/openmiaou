rm -f $1.ses; xvfb-run -a timeout ${2:-900} java -jar build/fr/freerouting.jar -de $1.dsn -do $1.ses -mp ${3:-20} -mt 1 -da > $1.frlog 2>&1; echo FIN >> $1.frlog
