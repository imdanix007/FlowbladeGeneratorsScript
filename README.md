# Flowblade Generators Script

A collection of custom Python scripts for creating stylish text animations and visual effects using the **Flowblade Video Editor Generators**.

These scripts are designed to extend Flowblade's built-in capabilities and help create cinematic titles and animated text effects for video projects.

**Tested with Flowblade 2.24**

## About This Project

This repository contains custom generator scripts developed with the assistance of ChatGPT and tested with Flowblade 2.24.

The scripts can be integrated into Flowblade to create additional text animation effects and enhance your video editing workflow.

## Requirements

- Linux operating system
- Flowblade Video Editor 2.24
- Python and the required dependencies for Flowblade generators

## Installation Guide

The following installation method is based on my setup using Linux Mint 27 and Flowblade (2.22) installed through the Software Manager.

### 1. Install Flowblade

Install Flowblade(2.22) using the Linux Mint Software Manager or your distro package manager.

This provides Flowblade along with the required system dependencies.

or

You can manually install dependencies

### 2. Get Latest version of Flowblade (2.24)

Open a terminal and clone the official Flowblade source repository:

```bash
git clone https://github.com/jliljebl/flowblade.git
```

This creates a local copy of the Flowblade source code.

### 3. Download This Repository

Clone this repository:

```bash
git clone https://github.com/imdanix007/FlowbladeGeneratorsScript.git
```

Alternatively, download the repository as a ZIP file from GitHub.

### 4. Copy the Generator Scripts

Copy the required script folders from this repository into the following Flowblade directory:

```text
flowblade-trunk/Flowblade/res/mediaplugins/
```

### 5. Update the Plugins Configuration

Open the `plugins.json` file included with the generator scripts.

Copy the required plugin configuration entries and add them to the `plugins.json` file located at:

```text
flowblade-trunk/Flowblade/res/mediaplugins/
```

Make sure the JSON structure remains valid and avoid duplicating existing plugin entries.

### 6. Launch Flowblade

Launch Flowblade and check the available generators.

The newly added scripts should appear among the available generator options if the installation and configuration are correct.

## How I Use It

My setup:

- Linux Mint 27
- Flowblade installed through Software Manager
- Official Flowblade source repository cloned locally
- Custom generator scripts added to the Flowblade `mediaplugins` directory

This approach allows me to use the installed application and its dependencies while extending the generator functionality using the source repository.

## Disclaimer

These scripts are community-created extensions and are not officially part of Flowblade.

They were generated with assistance from ChatGPT and tested with Flowblade 2.24.

Compatibility with other Flowblade versions or Linux distributions has not been verified.

## Contributions

Suggestions, feedback, and improvements are welcome.

If you find a bug or have an idea for a new text animation effect, feel free to open an issue or submit a pull request.

## Credits

- [Flowblade Video Editor](https://github.com/jliljebl/flowblade)
- OpenAI ChatGPT, for assistance in script development


