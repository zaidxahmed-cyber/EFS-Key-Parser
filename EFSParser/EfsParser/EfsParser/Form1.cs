using System;
using System.Diagnostics;
using System.IO;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace EfsParser
{
    public partial class Form1 : Form
    {
        public Form1()
        {
            InitializeComponent();
        }

        private async void button1_Click(object sender, EventArgs e)
        {
            // Disable the button to prevent multiple clicks during execution
            button1.Enabled = false;

            try
            {
                // Get the application's base directory
                string scriptBasePath = Path.GetFullPath(Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "..", "..", "..", "..", "..", "PartA"));

                // Define the paths to your PowerShell and Python scripts using relative paths
                string[] powershellScripts = new string[]
                {
                    Path.Combine(scriptBasePath,"1.ps1"),
                    Path.Combine(scriptBasePath,"2.ps1"),
                    Path.Combine(scriptBasePath,"3.ps1"),
                    Path.Combine(scriptBasePath,"4.ps1"),
                    Path.Combine(scriptBasePath,"5.ps1"),
                    Path.Combine(scriptBasePath,"6.ps1")
                };

                string pythonScriptPath = Path.Combine(scriptBasePath, "7.py");

                // Run each PowerShell script in order asynchronously
                foreach (var scriptPath in powershellScripts)
                {
                    await RunPowerShellScriptAsync(scriptPath);
                }

                // Run the Python script asynchronously
                await RunPythonScriptAsync(pythonScriptPath);

                MessageBox.Show("All scripts have been executed successfully.", "Success");
            }
            catch (Exception ex)
            {
                MessageBox.Show($"An error occurred: {ex.Message}", "Error");
            }
            finally
            {
                // Re-enable the button after execution completes
                button1.Enabled = true;
            }
        }

        private async Task RunPowerShellScriptAsync(string scriptPath)
        {
            try
            {
                ProcessStartInfo processInfo = new ProcessStartInfo()
                {
                    FileName = "powershell.exe",
                    Arguments = $"-ExecutionPolicy Bypass -File \"{scriptPath}\"",
                    UseShellExecute = true,
                    CreateNoWindow = false,
                    Verb = "runas" // Run as administrator
                };

                Process process = new Process() { StartInfo = processInfo };
                process.Start();

                // Wait for the PowerShell process to finish
                await Task.Run(() => process.WaitForExit());
            }
            catch (Exception ex)
            {
                MessageBox.Show($"Error running PowerShell script {scriptPath}: {ex.Message}", "Error");
            }
        }

        private async Task RunPythonScriptAsync(string scriptPath)
        {
            try
            {
                ProcessStartInfo processInfo = new ProcessStartInfo()
                {
                    FileName = "cmd.exe",
                    Arguments = $"/K python \"{scriptPath}\"",
                    UseShellExecute = true,
                    CreateNoWindow = false
                };

                Process process = new Process() { StartInfo = processInfo };

                // Start the process and wait asynchronously for it to exit
                process.Start();
                await Task.Run(() => process.WaitForExit());
            }
            catch (Exception ex)
            {
                MessageBox.Show($"Error running Python script: {ex.Message}", "Error");
            }
        }

        private void textBox1_TextChanged(object sender, EventArgs e)
        {
            // Handle text box changes if necessary
        }

        private async void button2_Click(object sender, EventArgs e)
        {
            // Disable the button to prevent multiple clicks during execution
            button2.Enabled = false;

            try
            {
                // Get the application's base directory
                string scriptBasePath = Path.GetFullPath(Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "..", "..", "..", "..", "..", "PartB"));

                // Define the paths to the PowerShell and Python scripts using relative paths
                string[] scriptPaths = new string[]
                {
                    Path.Combine(scriptBasePath,"export.py"),
                    Path.Combine(scriptBasePath,"script1.ps1"),
                    Path.Combine(scriptBasePath, "script2.py"),
                    Path.Combine(scriptBasePath,  "script3.py"),
                    Path.Combine(scriptBasePath, "script4.py"),
                    Path.Combine(scriptBasePath,  "script5.py"),
                    Path.Combine(scriptBasePath,  "script6.ps1")
                };

                // Execute each script in order asynchronously
                foreach (var scriptPath in scriptPaths)
                {
                    string fileExtension = Path.GetExtension(scriptPath).ToLower();

                    if (fileExtension == ".ps1")
                    {
                        // Run PowerShell script as administrator
                        await RunPowerShellScriptAsAdminAsync(scriptPath);
                    }
                    else if (fileExtension == ".py")
                    {
                        // Run Python script as administrator
                        await RunPythonScriptAsAdminAsync(scriptPath);
                    }
                }

                // Notify user of successful execution
                MessageBox.Show("All scripts have been executed successfully as administrator.", "Success");
            }
            catch (Exception ex)
            {
                // Handle any errors during execution
                MessageBox.Show($"An error occurred: {ex.Message}", "Error");
            }
            finally
            {
                // Re-enable the button after execution completes
                button2.Enabled = true;
            }
        }

        private async Task RunPowerShellScriptAsAdminAsync(string scriptPath)
        {
            try
            {
                ProcessStartInfo processInfo = new ProcessStartInfo
                {
                    FileName = "powershell.exe",
                    Arguments = $"-ExecutionPolicy Bypass -File \"{scriptPath}\"",
                    UseShellExecute = true,
                    CreateNoWindow = false,
                    Verb = "runas" // Run as administrator
                };

                Process process = new Process { StartInfo = processInfo };
                process.Start();

                // Wait for the PowerShell process to finish
                await Task.Run(() => process.WaitForExit());
            }
            catch (Exception ex)
            {
                MessageBox.Show($"Error running PowerShell script {scriptPath}: {ex.Message}", "Error");
            }
        }

        private async Task RunPythonScriptAsAdminAsync(string scriptPath)
        {
            try
            {
                ProcessStartInfo processInfo = new ProcessStartInfo
                {
                    FileName = "cmd.exe",
                    Arguments = $"/K python \"{scriptPath}\"",
                    UseShellExecute = true,
                    CreateNoWindow = false,
                    Verb = "runas" // Run as administrator
                };

                Process process = new Process { StartInfo = processInfo };
                process.Start();

                // Wait for the Python process to finish
                await Task.Run(() => process.WaitForExit());
            }
            catch (Exception ex)
            {
                MessageBox.Show($"Error running Python script {scriptPath}: {ex.Message}", "Error");
            }
        }
    }
}
