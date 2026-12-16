// Kit versi 2 video cakey: memakai kit cerah yang sama, tapi waktu kejadian dari src/cakey2.json
import data from "../cakey2.json";

export * from "../cakey/kit";
export const EV = data.ev as Record<string, number>;
/** waktu mulai tiap adegan */
export const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
