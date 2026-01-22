# Charset Converter Tool

A powerful and modern character encoding converter tool with support for 80+ encoding formats. Built with Python and tkinter GUI framework.

![Python](https://img.shields.io/badge/python-3.7%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

- **Modern GUI Interface** - Clean and beautiful user interface with Chinese language support
- **Batch File Conversion** - Support single or multiple file conversion simultaneously
- **Auto Encoding Detection** - Automatically detect source file encoding using chardet library with confidence display
- **80+ Encoding Support** - Support for Unicode, Chinese, Japanese, Korean, European and many other encodings
- **Encoding Search** - Quick search and select target encoding format
- **Real-time Progress** - Progress bar and detailed logs showing conversion status
- **Smart Output Management** - Automatically create timestamped output directory in source file location
- **File Numbering** - File list with sequential numbers for clarity

## Supported Encodings

### Unicode Encodings

- UTF-8 (No BOM)
- UTF-8-SIG (With BOM)
- UTF-16 (LE/BE)
- UTF-32 (LE/BE)
- ASCII

### Chinese Encodings

- **GB18030** - Unified Chinese standard
- **GBK** - Simplified Chinese
- **GB2312** - Simplified Chinese
- **HZ-GB-2312** - Simplified Chinese
- **Big5** - Traditional Chinese

### Japanese Encodings

- **Shift_JIS** - Japanese industrial standard
- **EUC-JP** - Extended Unix encoding
- **CP932** - Windows Japanese
- **ISO-2022-JP** - ISO standard Japanese
- **Shift_JIS_2004** - 2004 standard
- **Shift_JISx0213** - Extended character set

### Korean Encodings

- **EUC-KR** - Extended Unix encoding
- **CP949** - Windows Korean
- **ISO-2022-KR** - ISO standard Korean
- **Johab** - Korean character arrangement

### Thai Encodings

- **TIS-620** - Thai industrial standard
- **CP874** - Windows Thai

### Arabic Encodings

- **CP720** - Arabic
- **CP864** - Arabic
- **ISO-8859-6** - ISO standard Arabic
- **Windows-1256** - Windows Arabic

### Hebrew Encodings

- **CP856** - Hebrew
- **CP862** - Hebrew
- **ISO-8859-8** - ISO standard Hebrew
- **Windows-1255** - Windows Hebrew

### Vietnamese Encodings

- **Windows-1258** - Windows Vietnamese

### Cyrillic Encodings

- **KOI8-R** - Russian
- **KOI8-U** - Ukrainian
- **KOI8-T** - Tajik
- **MacCyrillic** - Mac Cyrillic
- **CP855** - DOS Cyrillic
- **CP866** - DOS Cyrillic
- **ISO-8859-5** - ISO standard Cyrillic
- **Windows-1251** - Windows Cyrillic

### European Language Encodings

- **ISO-8859-1** - Western European (Dutch, English, Finnish, French, German, Italian, Portuguese, Spanish)
- **ISO-8859-2** - Central European (Croatian, Czech, Hungarian, Polish, Romanian, Slovak, Slovenian)
- **ISO-8859-3** - South European
- **ISO-8859-4** - Northern European (Estonian, Latvian, Lithuanian)
- **ISO-8859-5** - Cyrillic
- **ISO-8859-6** - Arabic
- **ISO-8859-7** - Greek
- **ISO-8859-8** - Hebrew
- **ISO-8859-9** - Turkish
- **ISO-8859-10** - Northern European
- **ISO-8859-11** - Thai
- **ISO-8859-13** - Baltic
- **ISO-8859-14** - Celtic
- **ISO-8859-15** - Western European (with Euro)
- **ISO-8859-16** - Southeast European

### Windows Code Pages

- **Windows-1250** - Central European
- **Windows-1251** - Cyrillic
- **Windows-1252** - Western European
- **Windows-1253** - Greek
- **Windows-1254** - Turkish
- **Windows-1255** - Hebrew
- **Windows-1256** - Arabic
- **Windows-1257** - Baltic
- **Windows-1258** - Vietnamese

### Mac Encodings

- **MacRoman** - Western European
- **MacLatin2** - Central European
- **MacCyrillic** - Cyrillic
- **MacGreek** - Greek
- **MacIceland** - Icelandic
- **MacTurkish** - Turkish

### DOS Code Pages

- **CP437** - US English
- **CP500** - EBCDIC International
- **CP850** - Multi-language Western European
- **CP852** - Central European
- **CP855** - Cyrillic
- **CP857** - Turkish
- **CP858** - Multi-language Western European
- **CP860** - Portuguese
- **CP861** - Icelandic
- **CP862** - Hebrew
- **CP863** - French (Canada)
- **CP864** - Arabic
- **CP865** - Northern European
- **CP866** - Cyrillic
- **CP874** - Thai
- **CP875** - Greek

### Other Encodings

- **Latin-1** to **Latin-10** - Various Latin encodings
- **CP037** - EBCDIC US
- **CP424** - EBCDIC Hebrew
- **CP737** - EBCDIC Greek
- **CP775** - Baltic
- **KZ1048** - Kazakh
- **PTCP154** - Kazakh

## Quick Start

### Requirements

- Python 3.7 or higher
- Windows / macOS / Linux operating system
- 50MB available disk space
- 512MB RAM (minimum)

### Installation

1. **Clone or Download Project**
   
   ```bash
   git clone git@github.com:qiuzhiyei/charset_converter_tool.git
   cd charset_converter_tool
   ```

2. **Install Dependencies**
   
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Program**
   
   ```bash
   python charset_converter_tool.py
   ```

### Dependencies

- `chardet>=5.0.0` - Character encoding auto-detection library
- `tkinter` - Python standard GUI library (usually installed with Python)

## Usage Guide

### Step 1: Select Files

- Click **"Select Single File"** button to select one file
- Or click **"Select Multiple Files"** button to select multiple files
- Selected files will be displayed in the file list with sequential numbers (01, 02, 03...)
- Click **"Clear List"** button to clear all selected files

### Step 2: Select Target Encoding

- Select the encoding format you want to convert to from the **"Target Encoding"** dropdown list
- Default selection is `utf-8` (recommended)
- If you can't find the encoding you want, click the **"Search"** button
- In the search window, enter part of the encoding name and press Enter or click Search
- Click to select the encoding from the search results

### Step 3: Configure Output Directory (Optional)

- By default, converted files will be saved in the `CharsetConv_timestamp` folder in the source file directory
- For example: if source file is in `D:\Documents\`, output directory is `D:\Documents\CharsetConv_20240122_143025`
- Click **"Custom Directory"** button to choose a different output location

### Step 4: Start Conversion

- Click **"Start Conversion"** button
- The program will automatically:
  - Detect the original encoding of each file
  - Display detection confidence (percentage)
  - Convert files to target encoding
  - Display detailed conversion information in the log area
  - Update progress bar showing conversion progress
- After conversion is complete, a prompt will show the number of successes and failures

### Conversion Log Description

The log area uses different colors to display different types of information:

- **Blue** - Information messages
- **Green** - Conversion successful
- **Red** - Error messages
- **Orange** - Warning messages

## Usage Examples

### Example 1: Single File Conversion

1. Click "Select Single File"
2. Select `D:\Documents\old_gbk.txt`
3. Select target encoding as `utf-8`
4. Click "Start Conversion"
5. Converted file is saved in `D:\Documents\CharsetConv_20240122_143025\old_gbk.txt`

### Example 2: Batch Conversion

1. Click "Select Multiple Files"
2. Select 5 files at once
3. Select target encoding as `gb18030`
4. Click "Start Conversion"
5. All 5 files are converted and saved in the timestamped folder in the source file directory

### Example 3: Search Encoding

1. Click "Search" button
2. Enter "shift" to search for Japanese encodings
3. Select `shift_jis` from the results
4. Start conversion

## Technical Implementation

### Core Technology Stack

- **Python 3.7+** - Main programming language
- **tkinter** - GUI framework
- **chardet** - Encoding detection
- **threading** - Multi-threaded processing to prevent UI freezing

### Encoding Detection Principle

- Use `chardet` library to read file binary data
- Detect character encoding through statistical analysis
- Return encoding name and confidence level (0-100%)
- Higher confidence means more accurate detection

### Error Handling

- Use `errors='replace'` mode to handle encoding errors
- Unconvertible characters will be replaced with placeholders
- Single file failure doesn't affect other file conversions
- Detailed error messages will be displayed in the log

### Performance Optimization

- Multi-threaded conversion to keep UI responsive
- Real-time progress updates
- Batch processing of multiple files

## Troubleshooting

### Issue 1: Program Won't Start

**Solution**:

- Ensure Python 3.7+ is installed
- Ensure tkinter is installed (usually comes with Python on Windows)
- Linux/Mac may need separate installation: `sudo apt-get install python3-tk`

### Issue 2: Inaccurate Encoding Detection

**Causes**:

- File is too small with insufficient sample
- File content is special and hard to judge
- Mixed encodings

**Solutions**:

- Ensure file has sufficient content
- Check confidence level in the log
- If confidence is low, you can manually specify source encoding

### Issue 3: Garbled Text After Conversion

**Causes**:

- Source encoding detection error
- Target encoding doesn't support certain characters

**Solutions**:

- Check the detected encoding in the log
- Try different target encodings
- Verify if the source file is actually the detected encoding

### Issue 4: Cannot Write to Output Directory

**Causes**:

- Output directory is read-only
- File is occupied by another program

**Solutions**:

- Close open files
- Check directory permissions
- Choose a different output directory

## Project Structure

```
charset_converter_tool/
©À©¤©¤ charset_converter_tool.py    # Main program file
©À©¤©¤ requirements.txt         # Dependency list
©À©¤©¤ README.md             # Project documentation (English)
©À©¤©¤ README.zh.md          # Project documentation (Chinese)
©¸©¤©¤ CharsetConv_*/        # Conversion output directories (auto-generated)
```

## Contributing

Contributions are welcome! If you have improvement suggestions or found bugs:

1. Fork this project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Development Roadmap

- [ ] Add drag and drop file support
- [ ] Support recursive folder conversion
- [ ] Add conversion history
- [ ] Support more file formats (CSV, JSON, etc.)
- [ ] Add command line mode
- [ ] Support batch renaming
- [ ] Add conversion preview feature

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details

## Author

- **Project Name**: Charset Converter Tool
- **Development Language**: Python
- **GUI Framework**: tkinter

## Acknowledgments

- [chardet](https://github.com/chardet/chardet) - Powerful character encoding detection library
- [Python](https://www.python.org/) - Excellent programming language
- [tkinter](https://docs.python.org/3/library/tkinter.html) - Python standard GUI library

## Feedback & Support

If you encounter any issues or have any suggestions while using:

- Submit an [Issue](https://github.com/your-username/CharsetConv/issues)
- Join [Discussions](https://github.com/your-username/CharsetConv/discussions)
- Give the project a [Star](https://github.com/your-username/CharsetConv)


**If this project helps you, please give it a Star!**
