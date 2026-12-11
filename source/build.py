import sys
s=open('/home/user/evapp/src.html').read()
css=open('/tmp/lf/package/dist/leaflet.css').read()
js=open('/tmp/lf/package/dist/leaflet.js').read()
s=s.replace('/*LEAFLET_CSS*/',css,1).replace('/*LEAFLET_JS*/',js.replace('</script','<\\/script'),1)
open(sys.argv[1],'w').write(s)
