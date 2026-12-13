from flask import Flask, render_template, request, send_file
import subprocess, os, glob, time

app = Flask(__name__)
DOWNLOAD_FOLDER = '/tmp/downloads'
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    url = request.form.get('url', '').split('?list=')[0].split('&list=')[0]
    fmt = request.form.get('format')
    quality = request.form.get('quality', '720')
    uid = str(int(time.time()))
    out_tmpl = os.path.join(DOWNLOAD_FOLDER, f'{uid}_%(title)s.%(ext)s')
    if fmt == 'mp3':
        cmd = ['python', '-m', 'yt_dlp', '-x', '--audio-format', 'mp3', '-o', out_tmpl, url]
    else:
        f_str = f'bestvideo[height<={quality}][ext=mp4]+bestaudio[ext=m4a]/best[height<={quality}][ext=mp4]/best'
        cmd = ['python', '-m', 'yt_dlp', '-f', f_str, '--merge-output-format', 'mp4', '-o', out_tmpl, url]
    subprocess.run(cmd)
    files = glob.glob(os.path.join(DOWNLOAD_FOLDER, f'{uid}_*'))
    if files:
        return send_file(files[0], as_attachment=True)
    return '<h3>Download Failed! Link-a check pannunga.</h3><a href="/">Back</a>'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)