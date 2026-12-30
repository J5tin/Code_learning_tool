git clone https://github.com/mei-tan/yearbook.git
cd yearbook
git checkout -b add-mei
echo "I like chess." > mei.md
git add mei.md
git commit -m "Add Mei to the yearbook"
git push -u origin add-mei
