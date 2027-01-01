cy.use_fast_gi=False; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=3; cy.transparent_max_bounces=14
sc.view_settings.look='AgX - High Contrast'; EX0=float(os.environ.get('EX','-1.25'))
_g0=gerak_orang
def gerak_orang(t):      # + bukaan lensa: mata menyesuaikan saat masuk showroom lalu kembali
    _g0(t); s=lambda a,b: min(max((t-a)/(b-a),0),1); f=lambda u:u*u*(3-2*u); sc.view_settings.exposure=EX0+1.15*f(s(11.3,13.2))*(1-f(s(16.6,18.4)))
