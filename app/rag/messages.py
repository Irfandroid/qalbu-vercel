"""User-facing copy for non-generated Lepas Rasa responses.

Keeping this text in one module makes the product language reviewable without
reading orchestration code. Generated reflections never come from here.
"""

# Safety
IMMEDIATE_DANGER_FALLBACK = "Jika ada bahaya segera, hubungi layanan darurat setempat."
HUMAN_SUPPORT_NOTE = (
    "Jika keadaan terasa makin berat, hubungi orang tepercaya atau tenaga "
    "kesehatan mental yang dapat mendampingi secara langsung."
)

# Retrieval fallbacks
NO_RELEVANT_CONTEXT = (
    "Aku belum menemukan ayat yang cukup relevan. "
    "Coba ceritakan kembali dengan kata yang lebih spesifik."
)

# The SSE endpoint uses a compact bubble; this longer copy is for future
# non-streaming clients.
TRANSLATION_UNAVAILABLE_BRIEF = (
    "Terjemahan Indonesia terverifikasi belum tersedia. "
    "Lepas Rasa tidak akan menerjemahkan atau membuat refleksi dari model."
)

SOURCES_ONLY = (
    "Refleksi AI sedang tidak tersedia saat ini. Sumber Al-Qur'an hasil pencarian "
    "tetap ditampilkan agar kamu dapat membacanya dan menilainya sendiri dengan tenang."
)

# Scope routing
SCOPE_LIMIT = (
    "Lepas Rasa saat ini berfokus pada ruang refleksi dan informasi berbasis sumber "
    "Al-Qur'an. Untuk pertanyaan praktis atau umum, gunakan sumber yang "
    "sesuai; Lepas Rasa dapat membantu bila kamu ingin membahas sisi reflektifnya."
)
OUT_OF_SCOPE = (
    "Pertanyaan itu berada di luar ruang refleksi Lepas Rasa. "
    "Ceritakan perasaan atau keadaan yang sedang kamu hadapi agar Lepas Rasa "
    "dapat mencari sumber Al-Qur'an yang relevan."
)
NEEDS_CLARIFICATION = (
    "Bisa ceritakan sedikit lebih spesifik tentang hal yang ingin kamu pahami? "
    "Lepas Rasa dapat membantu refleksi dan mencari sumber Al-Qur'an yang relevan."
)
