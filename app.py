from flask import Flask, redirect, render_template, request, send_file
import subprocess
import os
import time
from plotting.log_plots import generate_time_plot, generate_level_plot, generate_event_plot

#main page
app = Flask(__name__)
@app.route('/')
def mainpage():
    return render_template('upload.html')
#upload page
@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    global csv_name
    file = request.files['logfile']
    name = file.filename

    if name == '':
        return render_template('fnotf.html')
    else:
        # Save the uploaded file to the /uploads 
        log_path = os.path.join('uploads', name)
        file.save(log_path)
        # Naming the csv file
        csv_name = name.replace(".log", ".csv")
        csv_path =  os.path.join('uploads', csv_name)
        # Call the validate.sh script 
        result = subprocess.run(['bash', 'bash_scripts/validate.sh', log_path], capture_output=True, text=True)
        output = result.stdout

        # Check for errors from valid.sh
        if "notlog" in output:
            return render_template('notlog.html')
        elif "invalid" in output:
            return render_template('invalid.html')
        else:
            # If valid, render the display page with the entire CSV data
            return render_template('display.html', data=read_csv(csv_path))

#To download entire csv file
@app.route('/entire_download')
def all_download():
    return send_file(f"uploads/{csv_name}", as_attachment=True)


# Function to read CSV and return data as a list of rows
def read_csv(file_path):
    data = []
    with open(file_path, 'r') as file:
        for line in file:
        # Split each line by comma and strip any trailing newline characters
            row = line.strip().split(',')
            data.append(row)
    return data 


# For filtered csv file
@app.route('/filter', methods=['POST'])
def filter_logs():
    #get start and end time from useer    
    start_date = request.form['start-date']
    end_date = request.form['end-date']

    input_path = f"uploads/{csv_name}"
    output_path = f"uploads/filtered_{csv_name}"

    # Run the filter script
    result = subprocess.run(
        ['bash', 'bash_scripts/filter.sh', start_date, end_date, input_path, output_path],
        capture_output=True,
        text=True
    )
    #display the csv file in table but this time its filtered
    return render_template('display.html', data=read_csv(output_path))


#To download filtered_csv
@app.route('/download_filtered')
def download_filtered():
    output_path = f"uploads/filtered_{csv_name}"
    return send_file(output_path, as_attachment=True)

#Used for plotting to check if filtered_csv exists  then it will be used else default will be used
def get_current_csv_path():
    filtered = f"uploads/filtered_{csv_name}"
    return filtered if os.path.exists(filtered) else f"uploads/{csv_name}"

#To display plots
@app.route('/plots')
def show_plots():
    csv_path = get_current_csv_path()
    return render_template('plots.html',
                        time_plot=generate_time_plot(csv_path),
                        level_plot=generate_level_plot(csv_path),
                        event_plot=generate_event_plot(csv_path))


# Plot download routes
@app.route('/download_time')
def download_time():
    img = generate_time_plot(get_current_csv_path(), for_download=True)
    return send_file(img, mimetype='image/png', 
                   as_attachment=True,
                   download_name='events_over_time.png')

@app.route('/download_level')
def download_level():
    img = generate_level_plot(get_current_csv_path(), for_download=True)
    return send_file(img, mimetype='image/png',
                   as_attachment=True,
                   download_name='level_distribution.png')

@app.route('/download_event')
def download_event():
    img = generate_event_plot(get_current_csv_path(), for_download=True)
    return send_file(img, mimetype='image/png',
                   as_attachment=True,
                   download_name='event_distribution.png')


if __name__ == '__main__':
    app.run(debug=True)
