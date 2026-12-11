// DioStyle: satu template untuk semua video DIO DAIHATSU.
// Isi video ditulis sebagai data (DioConfig); tampilan diatur oleh mode.
//   mode "jedag"  -> cepat & energik (gaya v1-v2): zoom, whip, flash, teks Anton tebal
//   mode "elegan" -> iklan profesional (gaya v3): dissolve, slide, lower-third, Montserrat + Playfair

export type Mode = "jedag" | "elegan";

export type Transition = "cut" | "flash" | "zoom" | "whip" | "dissolve" | "slide" | "black";

// Latar tiap adegan.
//   motion: latar animasi tanpa footage (studio / red / night)
//   clip:   video dari public/ (mis. "clips/pasar.mp4"), t = detik mulai di klip
//   image:  foto dari public/ dengan gerak Ken Burns pelan
export type Bg =
  | { type: "motion"; look?: "studio" | "red" | "night" }
  | { type: "clip"; src: string; t?: number; rate?: number; dim?: number }
  | { type: "image"; src: string; dim?: number };

export type Text =
  | { style: "kicker"; lines: string[]; hl?: number } // pertanyaan / hook pembuka
  | { style: "title"; main: string; top?: string; sub?: string } // nama mobil besar
  | { style: "word"; lines: string[] } // satu kata kuat per ketukan
  | { style: "chip"; head: string; items: string[] } // daftar fitur, muncul bergantian
  | { style: "lower"; cat: string; main: string; sub?: string } // lower-third fitur
  | { style: "statement"; a: string; b: string }; // kalimat dua baris

export type Scene = {
  beats: number; // panjang adegan dalam ketukan lagu
  bg: Bg;
  in?: Transition; // transisi masuk; kosong = otomatis sesuai mode
  text?: Text;
  leak?: boolean; // kilau cahaya oranye-merah (jedag)
};

export type Cta = {
  beats: number;
  head: string; // mis. "PROMO AKHIR TAHUN"
  brand: string; // mis. "DAIHATSU GRAN MAX"
  tag?: string;
  promo: string[]; // mis. ["DP RINGAN", "ANGSURAN BERSAHABAT"]
  name: string;
  phone: string;
  note?: string;
  fine?: string;
  bg?: Bg;
};

export type DioConfig = {
  mode: Mode;
  fps: number;
  bpm: number; // tempo lagu
  t0: number; // detik ketukan pertama
  music?: string; // file di public/, boleh kosong
  brand: { make: string; model: string }; // label kecil di pojok
  scenes: Scene[];
  cta: Cta;
};
