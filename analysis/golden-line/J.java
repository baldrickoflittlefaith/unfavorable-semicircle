import java.awt.*; import java.awt.image.*; import java.io.*; import java.nio.file.*; import java.util.*;
/** Each line of stdin (font file, size, smoothing 0/1, text; tab between) is drawn at column 20, baseline row 20, in a picture of 40 rows; written as width, then bytes. */
class J { public static void main(String[] a) throws Exception {
  BufferedReader r = new BufferedReader(new InputStreamReader(System.in, "UTF-8")); DataOutputStream o = new DataOutputStream(new BufferedOutputStream(new FileOutputStream(a[0]))); Map<String, Font> m = new HashMap<>(); String l;
  while ((l = r.readLine()) != null) { String[] p = l.split("\t", 4); if (!m.containsKey(p[0])) m.put(p[0], Font.createFont(Font.TRUETYPE_FONT, new File(p[0])));
    Font f = m.get(p[0]).deriveFont(Float.parseFloat(p[1])); BufferedImage t = new BufferedImage(8, 8, BufferedImage.TYPE_BYTE_GRAY); Graphics2D q = t.createGraphics(); set(q, p[2]); int w = q.getFontMetrics(f).stringWidth(p[3]);
    BufferedImage b = new BufferedImage(w + 60, 40, BufferedImage.TYPE_INT_RGB); Graphics2D g = b.createGraphics(); set(g, p[2]); g.setFont(f); g.setColor(Color.WHITE); g.drawString(p[3], 20, 20);
    o.writeInt(w); for (int y = 0; y < 40; y++) for (int x = 0; x < w + 60; x++) o.writeByte(b.getRGB(x, y) & 255); }
  o.close(); }
  static void set(Graphics2D g, String s) { g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, s.equals("1") ? RenderingHints.VALUE_TEXT_ANTIALIAS_ON : RenderingHints.VALUE_TEXT_ANTIALIAS_OFF); } }
