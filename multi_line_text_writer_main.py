class TextFileWriter:
      """Writes multiple lines of text to a file"""

      def __init__(self, filename):
          self.filename = filename

      def write_lines(self):
          """Get input from user and write to file"""
          lines = []

          while True:
              line = input("Enter line: ").strip()
              if line:
                  lines.append(line)

              more = input("Are there more lines y/n? ").strip().lower()
              if more in ['n', 'no']:
                  break

          # Write to file
          with open(self.filename, 'w') as file:
              for line in lines:
                  file.write(line + '\n')

          print(f"\nSuccessfully wrote {len(lines)} lines to {self.filename}")

if __name__ == "__main__":
    writer = TextFileWriter("mylife.txt")
    writer.write_lines()