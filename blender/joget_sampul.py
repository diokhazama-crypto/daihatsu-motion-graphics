"""Sampul (thumbnail) "Joget Closing": Dio besar di depan tidak bisa berhenti joget, semua ikut, Pak Hendra cemberut diam.
python joget_sampul.py <keluar.png> [lebar] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import joget as J
K, j = J.K, J.joget; w = int(sys.argv[2]) if len(sys.argv) > 2 else 540; spp = int(sys.argv[3]) if len(sys.argv) > 3 else 8
J.reset(); J.set_kantor()
J.dio_awal(J.Tokoh('dio', (-.22, -2.35, 0), 3, K), 'teriak')
J.pose(J.Hendra((-1.12, -.50, 0), 10, K), mulut='cemberut', mata='buka', alis=-6, lirik=(3, -1), ki=(-.30, -.10, .66), ka=(.30, -.10, .66))
J.ob_pel(J.OB((1.36, -.95, 0), -10, K), .5)
J.pose(J.Kacab((-2.15, .75, 0), 12, K), 'tawa', **j(1.5, 'gantian', 1.1, mata='sipit', alis=-.4))
J.kertas_terbang(9, 5, 1.7, (3.0, 3.9))
J.kam((0, 0, 2.20), 60, 4, fok=(0, -2.3, 2.2), f=2.2)
J.render(os.path.abspath(sys.argv[1]), w, w*16//9, spp)
