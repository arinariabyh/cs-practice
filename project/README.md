Анализ музыкальных характеристик треков Spotify

Автор: Рябых Арина

Исследовательский вопрос:
какие жанры и годы связаны с танцевальностью и энергичностью треков?

Источник данных
Использованный CSV-файл: `spotify_tracks.csv`
Источник: https://ml4ds.com/files/spotify_tracks.csv

Структура проекта
project/
README.md
report.md
data
рspotify_tracks.csv
src
load_data.py - чтение CSV
analysis.py - подсчёты, NumPy, графики, запись answers.txt
results
answers.txt # результаты расчётов
charts
by_genre.png
by_year.png
danceability_hist.png
scatter_dance_energy.png
dashboard
LINK.txt - ссылка на DataLens
dashboard.png - скриншот дашборда

Запуск программы
Требования: Python 3.10+, библиотеки numpy и matplotlib

Запуск из корня проекта:
python src/analysis.py

Дашборд
Ссылка размещена в LINK.txt, также добавлен скриншот дашборда