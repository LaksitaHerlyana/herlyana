import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv('nilai_siswa.csv')
print(data.info())
print(data.head())
print(data.describe())

print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])
 
matematika = data[data['Matpel'] == 'Matematika']
print(matematika)

bahasa_Inggris = data[data['Matpel'] == 'Inggris']
print(bahasa_Inggris)

bahasa_Indonesia = data[data['Matpel'] == 'Indonesia']
print(bahasa_Indonesia)

produktif = data[data['Matpel'] == 'Produktif']
print(produktif)

data.groupby('Matpel')['Nilai'].agg(['max','min'])

rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar', color=['blue', 'orange', 'green', 'red'])
plt.title('Rata-Rata Nilai per Matpel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

sns.boxplot(x='Matpel', y='Nilai', data=data)
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.tight_layout()
plt.show()

#1. Mapel mana yang memiliki rata-rata nilai tertinggi? Matematika

#2. Mapel mana yang memiliki nilai terendah? Produktif

#3. Bagaimana visualisasi membantu dalam memahami data?Memudahkan melihat perbandingan nilai antar mapel


#1. Apa hal baru yang kamu pelajari dari kegiatan analisis dan visualisasi data? Teknik visualisasi data menggunakan matplotlib dan seaborn untuk memahami distribusi nilai siswa.

#4. Kesulitan apa yang kamu alami dalam membuat grafik? Mengatur tampilan grafik agar lebih informatif dan menarik.

3#. Menurtu kamu AI apa membantu dalam analysis sebua data? Ya, AI dapat membantu dalam analisis data dengan menyediakan alat untuk visualisasi, statistik, dan interpretasi data yang lebih cepat dan akurat.