mkdir music-library
cd music-library
mkdir rock hip-hop favorites
echo "Tubthumping - Chumbawamba" > tubthumping.txt
echo "Nights - Frank Ocean" > nights.txt
echo "Gangnam Style - PSY" > gangnam-style.txt
mv tubthumping.txt rock/
mv nights.txt gangnam-style.txt hip-hop/
cp hip-hop/nights.txt favorites/
ls -R
