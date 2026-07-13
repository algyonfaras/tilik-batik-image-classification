from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
from PIL import Image
import numpy as np
import os 

app = Flask(__name__)
model = load_model('model/model_batik_mobilenetv2_retrained.h5')

class_names = [
    'Batik Cap Asem Arang',
    'Batik Cap Asem Sinom',
    'Batik Cap Asem Warak',
    'Batik Cap Blekok',
    'Batik Cap Blekok Warak',
    'Batik Cap Gambang Semarangan',
    'Batik Cap Kembang Sepatu',
    'Batik Cap Semarangan',
    'Batik Cap Tugu Muda',
    'Batik Cap Warak Beras Utah',
    'Non Batik Semarang',
]

@app.route('/')
def index():
    return render_template('index.html')

# Route untuk halaman about
@app.route('/about')
def about():
    return render_template('about.html')

# Route untuk halaman learn / blog
@app.route('/learn')
def learn():
    return render_template('learn.html')

@app.route('/search')
def search():
    keyword = request.args.get('search')
    # logic pencarian kamu di sini
    return render_template('search_result.html', keyword=keyword)

@app.route('/learn/<motif_slug>')
def learndetails(motif_slug):
    motifs = {
        'asem-arang': {
            'title': 'Batik Cap Asem Arang',
            'fonts': 'fonts/Poppins-Bold.tff',
            'img': 'img/batik/asem-arang.jpg',
            'description': [
                "Batik Asem Arang berasal dari Semarang dan membawa warisan filosofi mendalam melalui namanya yang unik. 'Asem' melambangkan kesegaran atau tantangan hidup, sedangkan 'Arang' menyimbolkan kekuatan dari kegelapan atau ketahanan spiritual. Dalam sejarahnya, motif ini berkembang sebagai simbol dari sikap tegas masyarakat Semarang dalam menghadapi dinamika kehidupan, terutama dalam menjaga integritas di tengah berbagai tantangan.",
                "Dari segi visual, motif Asem Arang dikenal dengan desain geometris dan pola yang konsisten serta tegas. Warna hitam mendominasi motif ini, menciptakan kontras yang kuat dengan elemen warna lain yang disisipkan sebagai simbol harmoni. Garis lurus dan titik-titik yang teratur menggambarkan struktur dan kestabilan yang diyakini sebagai fondasi kehidupan yang seimbang.",
                "Secara filosofis, batik ini menjadi pengingat akan pentingnya keteguhan dalam menjalani kehidupan. Meskipun dihadapkan pada situasi yang gelap atau berat, terdapat potensi harapan dan pencerahan yang tetap menyertai. Asem Arang mengajarkan bahwa dalam setiap kesulitan ada kekuatan, dan dalam kegelapan, cahaya bisa ditemukan."
            ]
        },
        'asem-sinom': {
            'title': 'Batik Cap Asem Sinom',
            'img': 'img/batik/asem-sinom.jpg',
            'description': [
                "Motif Asem Sinom juga berasal dari Semarang dan memiliki akar makna yang lebih lembut dan optimis dibandingkan Asem Arang. Kata 'sinom' merujuk pada daun muda, yang dalam budaya Jawa melambangkan pertumbuhan, harapan baru, dan kesegaran dalam kehidupan. Batik ini tercipta sebagai simbol awal yang penuh energi positif, sangat berkaitan dengan semangat muda dan regenerasi.",
                "Desainnya cenderung menampilkan elemen floral dan garis-garis lengkung yang menyatu harmonis, menggambarkan kehidupan yang tumbuh dan mengalir secara alami. Palet warnanya cerah, seringkali menggunakan warna pastel untuk menonjolkan sisi lembut dan ceria dari motif ini. Keindahan visualnya memperkuat makna bahwa kehidupan selalu menyimpan potensi baru untuk berkembang.",
                "Makna filosofis dari Asem Sinom terletak pada gagasan bahwa setiap awal, meskipun tampak kecil atau lemah, membawa kekuatan untuk tumbuh menjadi besar. Ia mengajarkan optimisme, bahwa dalam setiap perubahan terdapat kemungkinan positif yang layak disambut dengan semangat dan ketekunan."
            ]
        },
        'asem-warak': {
            'title': 'Batik Cap Asem Warak',
            'img': 'img/batik/asem-warak.jpg',
            'description': [
                "Sebagai pengembangan dari motif 'Asem', Batik Asem Warak menyatukan elemen mistis dari simbol 'warak' yaitu figur pelindung dalam budaya lokal. Motif ini menyampaikan narasi yang kuat tentang perlindungan dan kekuatan spiritual, mencerminkan hubungan masyarakat Semarang dengan warisan leluhur dan nilai-nilai sakral yang terus dijaga secara turun-temurun.",
                "Ciri khas desainnya terletak pada kompleksitas pola: garis-garis yang tegas berpadu dengan lengkungan halus dan simbol figuratif menyerupai makhluk pelindung. Warna-warna dalam motif ini memberikan kesan dalam dan penuh nuansa mistis, menguatkan kesan bahwa motif ini bukan sekadar visual, tetapi juga memiliki peran magis dan protektif.",
                "Filosofi utama Asem Warak adalah tentang kekuatan yang tidak terlihat—energi spiritual yang memberi perlindungan dan keteguhan hati. Dalam keseharian, motif ini menjadi pengingat bahwa manusia tidak berjalan sendiri, tetapi selalu berada dalam naungan nilai-nilai luhur yang diwariskan oleh leluhur mereka."
            ]
        },
        'blekok': {
            'title': 'Batik Cap Blekok',
            'img': 'img/batik/asem-blekok.jpg',
            'description': [
                "Batik Blekok merupakan salah satu motif khas Semarang yang mencerminkan kesederhanaan dalam bentuk namun kaya dalam makna. Nama 'Blekok' kemungkinan besar diambil dari citra bentuk lengkung atau alur yang mengalir mewakili filosofi hidup yang mengikuti arus tanpa kehilangan arah. Motif ini berkembang di kalangan masyarakat pesisir dan menggambarkan interaksi manusia dengan alam secara harmonis.",
                "Desain batik ini ditandai oleh pola mengalir, berbentuk lengkungan dan alur berulang yang menciptakan ritme visual. Tidak mencolok namun tetap dinamis, motif ini memakai warna-warna kontras yang tetap seimbang, menciptakan perpaduan antara keanggunan dan gerak. Pola berulang menjadi simbol dari kesinambungan dan keberlanjutan.",
                "Secara filosofis, Batik Blekok mengajarkan nilai keluwesan dan penerimaan. Seperti air yang terus mengalir, kehidupan pun harus dijalani dengan kebijaksanaan untuk menyesuaikan diri terhadap situasi. Motif ini mengingatkan bahwa kelenturan dan ketenangan dapat membawa seseorang menuju harmoni dan stabilitas hidup."
            ]
        },
        'blekok-warak': {
            'title': 'Batik Cap Blekok Warak',
            'img': 'img/batik/blekok-warak.jpg',
            'description': [
                "Blekok Warak merupakan varian yang lebih kompleks dari motif Blekok, dengan sentuhan simbolik warak yang memperkuat makna spiritual. Perpaduan antara pola alami dan unsur perlindungan menciptakan batik yang tidak hanya estetis, tetapi juga sarat makna dalam dimensi spiritual dan budaya lokal Semarang.",
                "Pola batik ini menggabungkan lengkungan khas Blekok dengan simbol figuratif seperti kepala warak atau ornamen magis. Warnanya lebih tajam dan tegas dibanding motif Blekok biasa, memperlihatkan kekuatan yang membaur dengan keindahan. Desainnya menyiratkan gerakan namun juga struktur, sebuah keseimbangan antara kebebasan dan keteguhan.",
                "Filosofinya menekankan pada konsep perlindungan dari energi negatif serta pentingnya hubungan antara dunia nyata dan spiritual. Batik ini mengajarkan bahwa dalam perjalanan hidup yang mengalir, manusia tetap membutuhkan kekuatan penjaga untuk menuntun dan melindungi jiwa dari rintangan yang tak kasat mata."
            ]
        },
        'gambang-semarangan': {
            'title': 'Batik Cap Gambang Semarangan',
            'img': 'img/batik/gambang-semarangan.jpg',
            'description': [
                "Batik Gambang Semarangan merupakan simbol kebangsawanan dan kemewahan yang diilhami oleh alat musik 'gambang' dari gamelan Jawa. Dalam budaya lokal, gambang tidak hanya mencerminkan musik, tetapi juga harmoni dan struktur sosial yang tertata. Batik ini lahir dari keinginan untuk mengabadikan nilai keindahan dan keteraturan dalam bentuk visual.",
                "Motif Gambang memunculkan pola seperti bilah-bilah kayu atau notasi nada yang disusun simetris. Warna gelap seperti hitam dan coklat dikombinasikan dengan aksen emas, memberikan kesan klasik, elegan, dan penuh wibawa. Tampilan ini mencerminkan rasa hormat terhadap nilai-nilai budaya dan estetika tinggi.",
                "Dalam filosofi, batik ini berbicara tentang keharmonisan dan keseimbangan hidup, seperti alunan gamelan yang tidak boleh timpang. Gambang Semarangan menanamkan kesadaran bahwa kehidupan ideal adalah yang mampu menjaga irama antara tanggung jawab, kebijaksanaan, dan keindahan dalam bertindak."
            ]
        },
        'kembang-sepatu': {
            'title': 'Batik Cap Kembang Sepatu',
            'img': 'img/batik/kembang sepatu.jpg',
            'description': [
                "Batik Kembang Sepatu menampilkan keindahan feminin dan energi pertumbuhan melalui inspirasi dari bentuk bunga. Motif ini tidak hanya menonjolkan keanggunan, tetapi juga menjadi simbol kedewasaan dalam berkarya. Dikenal luas di kalangan pembatik perempuan, motif ini menjadi refleksi kecantikan dan kekuatan yang menyatu.",
                "Secara desain, motif ini menghadirkan bentuk kelopak bunga dengan garis lengkung yang halus dan tajam secara bergantian. Kombinasi ini menghasilkan dinamika visual yang elegan dan modern, meski tetap berpijak pada akar tradisional. Warna-warna cerah seperti merah, jingga, atau kuning sering digunakan untuk menunjukkan semangat dan vitalitas.",
                "Filosofi dari Kembang Sepatu berkisar pada pertumbuhan pribadi dan apresiasi terhadap keindahan dalam proses hidup. Ia mengajarkan bahwa kehidupan adalah rangkaian pembelajaran yang mengarah pada kematangan, dan bahwa kekuatan tidak harus keras—tapi bisa hadir dalam bentuk kelembutan dan ketekunan."
            ]
        },
        'semarangan': {
            'title': 'Batik Cap  Semarangan',
            'img': 'img/batik/semarangan.jpg',
            'description': [
                "Batik Semarangan adalah manifestasi dari identitas kota Semarang sendiri. Ia lahir dari keinginan untuk merangkum dinamika budaya, sejarah, dan semangat modernitas kota pelabuhan ini. Motif ini sering dianggap sebagai simbol semangat warga kota: tangguh, inovatif, dan terbuka terhadap perubahan.",
                "Desainnya mencampurkan pola geometris dan floral dengan garis-garis tegas dan bentuk-bentuk yang kadang abstrak. Warna-warna yang digunakan lebih bervariasi dan kontras, menggambarkan kekayaan serta keberagaman sosial budaya masyarakat Semarang. Keunikan desain ini menjadikannya mudah dikenali sebagai ikon lokal.",
                "Maknanya terletak pada keseimbangan antara menjaga tradisi dan merespons zaman. Batik Semarangan mengajak pemakainya untuk bangga dengan akar budayanya, tetapi juga tidak takut untuk bereksperimen dan berkembang dalam menghadapi dunia yang terus berubah."
            ]
        },
        'tugu-muda': {
            'title': 'Batik Cap Tugu Muda',
            'img': 'img/batik/tugu-muda.jpg',
            'description': [
                "Motif ini mengambil inspirasi dari monumen bersejarah “Tugu Muda” yang menjadi simbol perjuangan di kota Semarang. Batik Tugu Muda hadir sebagai penghormatan terhadap semangat pemuda, pengorbanan, dan nilai-nilai nasionalisme. Ia menjadi visualisasi dari sejarah dan harapan masa depan.",
                "Ciri khas desainnya adalah elemen vertikal menyerupai tugu, disusun dalam pola simetris dengan garis-garis kuat dan padat. Warna-warna kontras seperti merah, hitam, dan putih kerap digunakan untuk menonjolkan kesan keberanian dan semangat juang. Desainnya memberikan kesan kokoh dan berani.",
                "Secara filosofi, Batik Tugu Muda mengandung pesan tentang pentingnya mengenang perjuangan masa lalu sekaligus mendorong semangat inovasi di masa kini. Ia menanamkan nilai bahwa sejarah adalah fondasi yang harus dihormati, sementara perubahan dan semangat muda adalah pendorong utama kemajuan."
            ]
        },
        'warak-beras-utah': {
            'title': 'Batik Cap Warak Beras Utah',
            'img': 'img/batik/warak-beras-utah.jpg',
            'description':[
                "Batik Warak Beras Utah menggabungkan dua simbol penting: Warak sebagai figur pelindung dan beras sebagai lambang kemakmuran. Istilah 'Utah' mungkin berasal dari konteks lokal tertentu, menguatkan nilai historis yang melekat pada batik ini. Motif ini lahir dari kombinasi antara mitologi, spiritualitas, dan simbol agraris.",
                "Desainnya sangat padat dan rumit, menampilkan elemen figuratif seperti kepala warak dan butiran beras yang tersusun harmonis. Pola ini mencerminkan kesatuan antara spiritualitas dan kehidupan sehari-hari. Warna-warna yang digunakan biasanya hangat dan netral, memberikan kesan keseimbangan dan kestabilan.",
                "Makna filosofis dari motif ini sangat mendalam: ia mengajarkan bahwa kemakmuran sejati datang dari kerja keras, perlindungan leluhur, dan sikap bersyukur. Warak Beras Utah mengingatkan bahwa hidup yang seimbang antara spiritual dan material akan membawa keberkahan dan kedamaian."
            ]
        },
    }

    motif = motifs.get(motif_slug)

    if motif is None:
        return "Motif tidak ditemukan", 404

    return render_template('learn-details.html', motif=motif)

# Route analisis batik
@app.route('/analyze')
def analyze():
    return render_template('analyze.html')

@app.route('/predict', methods=['POST'])
def predict():
    image_file = request.files['image']
    if image_file:
        filename = image_file.filename
        filepath = os.path.join('static/uploads', filename)
        image_file.save(filepath)

        img = Image.open(filepath).convert('RGB')
        img = img.resize((150, 150))
        img_array = img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        preds = model.predict(img_array)
        pred_index = np.argmax(preds)
        pred_class = class_names[pred_index]
        confidence = np.max(preds) * 100

        descriptions = {
                        'Batik Cap Asem Arang': "Batik Asem Arang memiliki warna coklat kehitaman yang khas dengan motif geometris.",
                        'Batik Cap Asem Sinom': "Batik Asem Sinom dikenal dengan motif bunga dan warna-warna cerah.",
                        'Batik Cap Asem Warak': "Batik Asem Warak memiliki pola yang menggambarkan makna filosofi dalam kebudayaan Jawa.",
                        'Batik Cap Blekok': "Batik Blekok memiliki motif burung dengan warna alami yang menenangkan.",
                        'Batik Cap Blekok Warak': "Batik Blekok Warak menggabungkan motif burung Blekok dengan filosofi Warak.",
                        'Batik Cap Gambang Semarangan': "Batik Gambang Semarangan menggambarkan alat musik tradisional Semarang.",
                        'Batik Cap Kembang Sepatu': "Motif Kembang Sepatu menggambarkan keindahan bunga sepatu yang menjadi ciri khas.",
                        'Batik Cap Semarangan': "Batik Semarangan dikenal dengan motif bunga dan filosofi kota Semarang.",
                        'Batik Cap Tugu Muda': "Motif Batik Tugu Muda menggambarkan tugu bersejarah yang menjadi simbol kota Semarang.",
                        'Batik Cap Warak Beras Utah': "Batik Warak Beras Utah memiliki warna cerah dengan motif flora tropis.",
                        'Non Batik Semarang': "Gambar ini bukan merupakan batik tradisional khas semarang.",
                     }


                    # Menyimpan deskripsi berdasarkan hasil prediksi
        description = descriptions.get(pred_class, "Deskripsi tidak tersedia.")

        return render_template('analyze.html', prediction=pred_class, confidence=f"{confidence:.2f}", description=description, filename=filename)

    return 'No image uploaded', 400

if __name__ == '__main__':
    app.run(debug=True, port=8000)

