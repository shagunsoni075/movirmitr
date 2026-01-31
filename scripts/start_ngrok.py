from pyngrok import ngrok, conf
# Optional: set auth token if available
# conf.get_default().auth_token = '<YOUR_NGROK_AUTH_TOKEN>'
# Open an HTTP tunnel on port 5001
t = ngrok.connect(5001, "http")
print('ngrok tunnel created:', t.public_url)
print('To stop the tunnel, terminate this process or run ngrok.disconnect("%s")' % t.public_url)
# Keep process alive
try:
    ngrok_process = ngrok.get_ngrok_process()
    ngrok_process.proc.wait()
except KeyboardInterrupt:
    print('Stopping tunnel')
    ngrok.disconnect(t.public_url)
    ngrok.kill()
