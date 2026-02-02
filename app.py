from flask import Flask, render_template,request,redirect,session,send_file
import sqlite3,os
app = Flask(__name__)
app.secret_key = os.urandom(32)  # Set a secret key for session management

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/tours')
def tours():
    return render_template('tours.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/america')
def america():
    return render_template('america.html')
# ------------------------------------------------
@app.route('/submit', methods=['POST'])
def submit_form():
    # Retrieve form data
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    place = request.form['place']
    message = request.form['message']

    # Connect to the SQLite database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()

# Create the GWT_contacts table if it doesn't exist
    cursor.execute('''CREATE TABLE IF NOT EXISTS GWT_contacts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT,
                    phone TEXT,
                    place TEXT,
                    message TEXT
                )''')

    # Insert the form data into the database
    cursor.execute("INSERT INTO GWT_contacts (name, email, phone, place, message) VALUES (?, ?, ?, ?, ?)",
                   (name, email, phone, place, message))

    # Commit the changes and close the database connection
    conn.commit()
    conn.close()

    # Redirect or render a success page
    return '''
        <script>
            alert('Form submitted successfully');
            window.location.href = "/contact";
        </script>
    '''
# -----------------------------------------------
@app.route('/admin')
def admin_page():
    # Check if the user is logged in
    if not session.get('logged_in'):
        return redirect('/login')
    # Connect to the SQLite database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()

    # Retrieve all the form data from the GWT_contacts table
    cursor.execute("SELECT * FROM GWT_contacts")
    rows = cursor.fetchall()

    # Close the database connection
    conn.close()

    # Render the admin.html template and pass the retrieved data to it
    return render_template('admin.html', data=rows)

@app.route('/delete/<int:id>', methods=['GET'])
def delete_entry(id):
    # Connect to the SQLite database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()

    # Delete the record with the provided id from the GWT_contacts table
    cursor.execute("DELETE FROM GWT_contacts WHERE id=?", (id,))

    # Commit the changes and close the database connection
    conn.commit()
    conn.close()

    # Redirect to the admin page or render a success message
    return redirect('/admin')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Retrieve the login form data
        username = request.form['username']
        password = request.form['password']

        # Perform your login validation here (e.g., check against the database)
        if username == 'Gateway' and password == 'Gateway@2023':
            session['logged_in'] = True  # Set session variable to indicate successful login
            return redirect('/admin')
        else:
            return 'Invalid credentials'

    return render_template('login.html')

@app.route('/logout')
def logout():
    session['logged_in'] = False  # Clear the session variable
    return redirect('/login')

@app.route('/download', methods=['POST'])
def download_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/AMERICA.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/america')

@app.route('/bali')
def bali():
    return render_template('bali.html')

@app.route('/balipdf', methods=['POST'])
def bali_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/BALI.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/bali')

@app.route('/srilanka')
def srilanka():
    return render_template('srilanka.html')

@app.route('/srilankapdf', methods=['POST'])
def srilanka_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/SRILANKA.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/srilanka')

@app.route('/egypt')
def egypt():
    return render_template('egypt.html')

@app.route('/egyptpdf', methods=['POST'])
def egypt_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/EGYPT.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/egypt')

@app.route('/greece')
def greece():
    return render_template('greece.html')

@app.route('/greecepdf', methods=['POST'])
def greece_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/GREECE.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/greece')

@app.route('/maldives')
def maldives():
    return render_template('maldives.html')

@app.route('/maldivespdf', methods=['POST'])
def maldives_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/MALDIVES.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/maldives')

@app.route('/isrel')
def isrel():
    return render_template('isrel.html')

@app.route('/isrelpdf', methods=['POST'])
def isrel_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/ISREL.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/isrel')

@app.route('/baku')
def baku():
    return render_template('baku.html')

@app.route('/bakupdf', methods=['POST'])
def baku_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/BAKU.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/baku')

@app.route('/almaty')
def almaty():
    return render_template('almaty.html')

@app.route('/almatypdf', methods=['POST'])
def almaty_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/ALMATY.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/almaty')

@app.route('/bhutan')
def bhutan():
    return render_template('bhutan.html')

@app.route('/bhutanpdf', methods=['POST'])
def bhutan_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/BHUTAN.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/bhutan')

@app.route('/croatia')
def croatia():
    return render_template('croatia.html')

@app.route('/croatiapdf', methods=['POST'])
def croatia_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/CROATIA.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/croatia')

@app.route('/thailand')
def thailand():
    return render_template('thailand.html')

@app.route('/thailandpdf', methods=['POST'])
def thailand_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/THAILAND.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/thailand')

@app.route('/turkey')
def turkey():
    return render_template('turkey.html')

@app.route('/turkeypdf', methods=['POST'])
def turkey_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/TURKEY.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/turkey')

@app.route('/japan')
def japan():
    return render_template('japan.html')

@app.route('/japanpdf', methods=['POST'])
def japan_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/JAPAN.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/japan')

@app.route('/mauritius')
def mauritius():
    return render_template('mauritius.html')

@app.route('/mauritiuspdf', methods=['POST'])
def mauritius_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/MAURITIUS.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/mauritius')

@app.route('/seychelles')
def seychelles():
    return render_template('seychelles.html')

@app.route('/seychellespdf', methods=['POST'])
def seychelles_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/SEYCHELLES.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/seychelles')

@app.route('/newzealand')
def newzealand():
    return render_template('newzealand.html')

@app.route('/newzealandpdf', methods=['POST'])
def newzealand_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/NEW ZEALAND.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/newzealand')

@app.route('/vietnam')
def vietnam():
    return render_template('vietnam.html')

@app.route('/vietnampdf', methods=['POST'])
def vietnam_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/VIETNAM.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/vietnam')

@app.route('/andaman')
def andaman():
    return render_template('andaman.html')

@app.route('/andamanpdf', methods=['POST'])
def andaman_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/ANDAMAN.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/andaman')

@app.route('/kashmir')
def kashmir():
    return render_template('kashmir.html')

@app.route('/kashmirpdf', methods=['POST'])
def kashmir_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/KASHMIR.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/kashmir')

@app.route('/beijing')
def beijing():
    return render_template('beijing.html')

@app.route('/beijingpdf', methods=['POST'])
def beijing_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/BEIJING.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/beijing')

@app.route('/southafrica')
def southafrica():
    return render_template('southafrica.html')

@app.route('/southafricapdf', methods=['POST'])
def southafrica_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/SOUTH AFRICA.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/southafrica')

@app.route('/shimla')
def shimla():
    return render_template('shimla.html')

@app.route('/shimlapdf', methods=['POST'])
def shimla_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/SHIMLA.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/shimla')

@app.route('/rajasthan')
def rajasthan():
    return render_template('rajasthan.html')

@app.route('/rajasthanpdf', methods=['POST'])
def rajasthan_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/RAJASTHAN.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/rajasthan')

@app.route('/lakshadweep')
def lakshadweep():
    return render_template('lakshadweep.html')

@app.route('/lakshadweeppdf', methods=['POST'])
def lakshadweep_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/LAKSHADWEEP.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/lakshadweep')

@app.route('/leh')
def leh():
    return render_template('leh.html')

@app.route('/lehpdf', methods=['POST'])
def leh_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/LEH.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/leh')

@app.route('/gujarat')
def gujarat():
    return render_template('gujarat.html')

@app.route('/gujaratpdf', methods=['POST'])
def gujarat_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/GUJARAT.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/gujarat')

@app.route('/delhi')
def delhi():
    return render_template('delhi.html')

@app.route('/delhipdf', methods=['POST'])
def delhi_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/DELHI.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/delhi')

@app.route('/darjeeling')
def darjeeling():
    return render_template('darjeeling.html')

@app.route('/darjeelingpdf', methods=['POST'])
def darjeeling_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/DARJEELING.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/darjeeling')

@app.route('/chardhum')
def chardhum():
    return render_template('chardhum.html')

@app.route('/chardhumgpdf', methods=['POST'])
def chardhum_pdf():
    if request.method == 'POST':
        # Path to the PDF file
        pdf_path = 'static/pdf/CHARDHUM.pdf'
        # Send the file for download
        return send_file(pdf_path, as_attachment=True)
    return redirect('/chardhum')

if __name__ == '__main__':
    app.run(port=8000,debug=True)
