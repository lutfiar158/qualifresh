"""Basis pengetahuan lokal buah dan sayuran untuk edukasi & penyimpanan."""

from __future__ import annotations

from typing import Any

from qualifresh.config import FALLBACK_PRODUCE_KEY

# Struktur seragam agar mudah diperluas mengikuti kelas pada dataset FruitQ.
PRODUCE_KNOWLEDGE: dict[str, dict[str, Any]] = {
    "Apel": {
        "icon": "🍎",
        "category": "Buah",
        "storage_days": {
            "Fresh": "14–28 hari",
            "Moderate": "2–4 hari",
            "Poor": "0 hari",
        },
        "storage_locations": {
            "Fresh": "Di kulkas (laci sayur 1–4°C)",
            "Moderate": "Di kulkas / segera konsumsi",
            "Poor": "Tidak disarankan disimpan",
        },
        "storage_tip": (
            "Simpan apel di laci sayur kulkas (crisper) bersuhu 1–4°C dalam kantong "
            "berlubang, dan jauhkan dari sayuran daun karena apel melepas gas etilen."
        ),
        "fun_facts": [
            "Sekitar 25% volume buah apel terdiri dari udara, itulah sebabnya apel bisa mengapung saat dimasukkan ke dalam air.",
            "Satu buah apel mengandung banyak pektin, yaitu serat larut alami yang sering dimanfaatkan sebagai pengental alami selai.",
            "Kulit apel menyimpan sebagian besar antioksidan dan seratnya, jadi mencuci bersih lalu memakannya dengan kulit jauh lebih bernutrisi.",
            "Di dunia terdapat lebih dari 7.500 varietas apel dengan tingkat kerenyahan, warna, dan rasa manis-asam yang berbeda-beda.",
            "Apel tetap terus 'bernapas' setelah dipetik; penyimpanan dingin di kulkas memperlambat laju respirasinya agar tidak cepat keriput.",
        ],
        "actions": {
            "Fresh": "Simpan di kulkas agar kerenyahannya bertahan lama dan periksa berkala bila ada satu buah yang mulai memar.",
            "Moderate": "Prioritaskan segera dimakan langsung atau diolah menjadi potongan buah, jus, saus apel, atau isian kue.",
            "Poor": "Jangan dikonsumsi bila muncul bagian lembek berair, bau fermentasi, atau jamur; segera pisahkan dari apel lain.",
        },
    },
    "Pisang": {
        "icon": "🍌",
        "category": "Buah",
        "storage_days": {
            "Fresh": "3–6 hari",
            "Moderate": "1–2 hari",
            "Poor": "0 hari",
        },
        "storage_locations": {
            "Fresh": "Di suhu ruang yang sejuk",
            "Moderate": "Suhu ruang / segera olah",
            "Poor": "Tidak disarankan disimpan",
        },
        "storage_tip": (
            "Simpan pisang di suhu ruang yang sejuk, gantung agar tidak memar, dan "
            "bungkus bagian pangkal tangkai untuk memperlambat pelepasan gas etilen."
        ),
        "fun_facts": [
            "Bintik cokelat pada kulit pisang yang matang menandakan pati telah berubah menjadi gula alami sehingga rasanya justru lebih manis.",
            "Secara botani buah pisang sebenarnya termasuk kategori beri (berry), sedangkan stroberi justru bukan.",
            "Kulit pisang bisa menghitam di kulkas karena cold injury, namun daging buah di dalamnya sering kali masih tetap layak untuk diolah.",
            "Pisang melepaskan gas etilen alami dari pangkal tangkainya yang juga dapat mempercepat pematangan buah lain di dekatnya.",
            "Pisang matang yang dibekukan tanpa kulit bisa diblender langsung menjadi es krim lembut alami tanpa tambahan gula.",
        ],
        "actions": {
            "Fresh": "Biarkan di suhu ruang dengan sirkulasi udara baik dan pantau perubahan warna kulit setiap hari.",
            "Moderate": "Segera konsumsi atau olah menjadi smoothie, pisang goreng, kolak, atau bekukan potongannya untuk bahan kue.",
            "Poor": "Jangan dikonsumsi apabila daging buah berlendir, berbau asam menyengat, atau berjamur; pisahkan dari buah lain.",
        },
    },
    "Tomat": {
        "icon": "🍅",
        "category": "Buah / Sayur",
        "storage_days": {
            "Fresh": "5–7 hari",
            "Moderate": "1–3 hari",
            "Poor": "0 hari",
        },
        "storage_locations": {
            "Fresh": "Di suhu ruang (teduh & kering)",
            "Moderate": "Suhu ruang / segera masak",
            "Poor": "Tidak disarankan disimpan",
        },
        "storage_tip": (
            "Simpan tomat utuh di suhu ruang jauh dari sinar matahari langsung dengan "
            "posisi tangkai menghadap ke bawah; masukkan kulkas hanya jika sudah sangat matang."
        ),
        "fun_facts": [
            "Secara botani tomat termasuk buah karena berasal dari bunga dan berbiji, tetapi secara kuliner sering diperlakukan sebagai sayuran.",
            "Menyimpan tomat yang belum terlalu matang di kulkas dapat membuat teksturnya bertepung dan mengurangi aroma segarnya.",
            "Kandungan likopen pada tomat justru lebih mudah diserap tubuh setelah tomat dimasak bersama sedikit minyak sehat.",
            "Bagian bekas tangkai tomat merupakan titik paling rentan kehilangan kelembapan, sehingga menaruhnya menghadap ke bawah membantu tomat lebih awet.",
            "Selain merah, tomat alami juga memiliki varietas berwarna kuning, oranye, hijau bergaris, hingga ungu gelap.",
        ],
        "actions": {
            "Fresh": "Simpan di suhu ruang agar rasa dan aromanya tetap optimal, lalu cek kelembapan kulitnya secara berkala.",
            "Moderate": "Prioritaskan segera dimasak menjadi tumisan, sambal, sup, atau saus tomat segar agar tidak terbuang.",
            "Poor": "Jangan dikonsumsi jika kulit pecah berair, berbau asam, atau berkapang; pisahkan agar tidak membusukkan tomat lain.",
        },
    },
    "Bayam": {
        "icon": "🥬",
        "category": "Sayuran Daun",
        "storage_days": {
            "Fresh": "3–5 hari",
            "Moderate": "1 hari",
            "Poor": "0 hari",
        },
        "storage_locations": {
            "Fresh": "Di kulkas (wadah kering berlapis tisu)",
            "Moderate": "Di kulkas / segera masak hari ini",
            "Poor": "Tidak disarankan disimpan",
        },
        "storage_tip": (
            "Jangan cuci bayam sebelum disimpan; bungkus dengan tisu dapur kering di "
            "dalam wadah tertutup atau kantong berlubang di kulkas untuk menyerap uap air."
        ),
        "fun_facts": [
            "Bayam mengandung lebih dari 90% air, sehingga volumenya langsung menyusut drastis hanya dalam beberapa menit saat ditumis.",
            "Air berlebih yang menempel di daun bayam saat disimpan di kulkas adalah pemicu utama daun cepat lembek dan berlendir.",
            "Bayam paling baik dimasak cepat atau dikukus singkat agar warna hijaunya tetap cerah dan vitamin larut airnya terjaga.",
            "Sayuran daun seperti bayam sangat sensitif terhadap gas etilen dari apel atau pisang, sehingga cepat menguning bila disimpan berdekatan.",
            "Selain dimasak bening atau tumis, daun bayam segar yang masih prima juga populer dicampurkan ke dalam smoothie hijau.",
        ],
        "actions": {
            "Fresh": "Simpan kering di laci sayuran kulkas dan pantau daunnya setiap hari agar tidak menguning karena lembap berlebih.",
            "Moderate": "Segera masak hari ini (misalnya sayur bening, tumisan, atau campuran telur) dan buang helai daun yang layu.",
            "Poor": "Jangan dikonsumsi jika daun sudah berlendir, menghitam, atau berbau busuk; segera buang dan pisahkan dari sayuran lain.",
        },
    },
    "Jeruk": {
        "icon": "🍊",
        "category": "Buah",
        "storage_days": {
            "Fresh": "14–21 hari",
            "Moderate": "2–4 hari",
            "Poor": "0 hari",
        },
        "storage_locations": {
            "Fresh": "Di kulkas atau ruang sejuk berpori",
            "Moderate": "Suhu ruang sejuk / segera konsumsi",
            "Poor": "Tidak disarankan disimpan",
        },
        "storage_tip": (
            "Simpan jeruk di tempat kering dengan sirkulasi udara baik atau di rak kulkas "
            "tanpa wadah kedap udara agar kelembapan tidak memicu jamur."
        ),
        "fun_facts": [
            "Kulit jeruk mengandung minyak atsiri aromatik yang sering dimanfaatkan sebagai pewangi alami maupun bahan zest pada masakan.",
            "Jeruk tidak terus bertambah manis setelah dipetik dari pohon, sehingga kualitas rasa sangat ditentukan saat panen.",
            "Wadah plastik tertutup rapat justru membuat jeruk cepat berkeringat dan mudah ditumbuhi jamur hijau di kulitnya.",
            "Lapisan putih di antara kulit dan daging jeruk (albedo) kaya akan serat dan flavonoid yang bermanfaat bagi tubuh.",
            "Satu buah jeruk ukuran sedang sudah dapat memenuhi sebagian besar kebutuhan vitamin C harian orang dewasa.",
        ],
        "actions": {
            "Fresh": "Simpan di area sejuk atau kulkas dalam jaring berpori dan periksa rutin bila ada bagian kulit yang melunak.",
            "Moderate": "Segera konsumsi langsung atau peras menjadi jus segar sebelum kulitnya mengering atau mulai berjamur.",
            "Poor": "Jangan dikonsumsi bila tampak jamur putih/hijau pada kulit atau daging buah berbau pahit; pisahkan segera.",
        },
    },
    "Timun": {
        "icon": "🥒",
        "category": "Sayuran Buah",
        "storage_days": {
            "Fresh": "5–7 hari",
            "Moderate": "1–2 hari",
            "Poor": "0 hari",
        },
        "storage_locations": {
            "Fresh": "Di rak depan kulkas (kondisi kering)",
            "Moderate": "Di kulkas / segera konsumsi",
            "Poor": "Tidak disarankan disimpan",
        },
        "storage_tip": (
            "Keringkan permukaan timun dan simpan di bagian depan rak kulkas (tidak terlalu "
            "beku), jauh dari buah penghasil etilen seperti apel dan tomat."
        ),
        "fun_facts": [
            "Mentimun terdiri dari sekitar 95% air, sehingga suhu bagian dalamnya dapat terasa lebih sejuk dibandingkan udara di sekitarnya.",
            "Menyimpan timun di bagian kulkas yang terlalu dingin (di bawah 4°C) dapat memicu bercak berair akibat chilling injury.",
            "Seperti apel dan jeruk, kulit timun menyimpan banyak serat dan vitamin K selama dicuci bersih sebelum dimakan.",
            "Timun termasuk keluarga labu-labuan (Cucurbitaceae), berkerabat dekat dengan melon, semangka, dan zucchini.",
            "Membungkus timun kering dengan tisu tipis membantu menyerap kondensasi agar tidak cepat berlendir di kulkas.",
        ],
        "actions": {
            "Fresh": "Simpan dalam keadaan kering di kulkas dan hindari suhu di bawah 4°C terlalu lama agar tidak mengalami chilling injury.",
            "Moderate": "Segera jadikan lalapan, acar, salad, atau infused water sebelum teksturnya menjadi keriput dan lembek.",
            "Poor": "Jangan dikonsumsi bila timun terasa berlendir, berair keruh, atau berbau asam; pisahkan dari sayuran lain.",
        },
    },
    FALLBACK_PRODUCE_KEY: {
        "icon": "🧺",
        "category": "Umum",
        "storage_days": {
            "Fresh": "3–7 hari",
            "Moderate": "1–2 hari",
            "Poor": "0 hari",
        },
        "storage_locations": {
            "Fresh": "Sesuai karakteristik bahan (sejuk/kulkas)",
            "Moderate": "Segera konsumsi atau olah",
            "Poor": "Tidak disarankan disimpan",
        },
        "storage_tip": (
            "Pisahkan buah penghasil etilen (apel, pisang, tomat) dari sayuran daun, dan "
            "pastikan bahan pangan tetap kering sebelum dimasukkan ke wadah simpan."
        ),
        "fun_facts": [
            "Menyimpan bahan pangan dengan metode yang tepat di rumah tangga dapat mengurangi food waste harian secara signifikan.",
            "Menerapkan prinsip FIFO (First In, First Out) di kulkas membantu bahan yang dibeli lebih dulu termakan sebelum layu.",
            "Satu bahan yang mulai membusuk melepaskan kelembapan dan spora yang dapat mempercepat kerusakan bahan segar di sebelahnya.",
            "Mencuci buah dan sayur sesaat sebelum dimasak atau dimakan—bukan sebelum disimpan—membantu menjaganya tetap kering dan lebih awet.",
        ],
        "actions": {
            "Fresh": "Simpan pada suhu dan kelembapan yang sesuai karakter bahannya, lalu pantau kondisi fisiknya secara berkala.",
            "Moderate": "Prioritaskan segera dikonsumsi atau diolah menjadi masakan, jus, atau bahan campuran agar tidak terbuang.",
            "Poor": "Jangan dikonsumsi apabila terdapat tanda busuk, berlendir, bau menyengat, atau jamur; pisahkan dari bahan segar lainnya.",
        },
    },
}


def get_produce_options() -> list[str]:
    """Mengembalikan daftar opsi bahan pangan dengan fallback di urutan terakhir."""
    specific_items = [key for key in PRODUCE_KNOWLEDGE if key != FALLBACK_PRODUCE_KEY]
    return [*specific_items, FALLBACK_PRODUCE_KEY]


def get_produce_info(produce_name: str) -> dict[str, Any]:
    """Mengambil entri knowledge base untuk bahan pangan dengan fallback aman."""
    return PRODUCE_KNOWLEDGE.get(produce_name, PRODUCE_KNOWLEDGE[FALLBACK_PRODUCE_KEY])
