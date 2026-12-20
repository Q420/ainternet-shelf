package ca.mrnight.syncfm;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * The number expander (Ben's catch, 2026-12-16: Kokoro garbles
 * numbers — the pronunciation tables hold no digit entries, so raw
 * symbols reach the voice). A deterministic text pass between the
 * Writer and the buffer: years, cardinals, decimals, percentages,
 * currency and ordinals become words. No lane calls, no state.
 *
 * A bare four-digit number between 1000 and 2099 is read as a year
 * ("2026" -> "twenty twenty-six"); the same digits carrying a
 * comma are a quantity ("1,200" -> "one thousand two hundred").
 * Story titles never pass through here — only spoken text.
 *
 * 6.0 (2026-12-19): Phonon normalizes numbers itself, so the
 * expander no longer stands between the Writer and the block —
 * blocks store the Writer's raw text now. The expander's one
 * remaining seat is the device voice's speak site in
 * PlaybackService, which keeps exactly the behaviour it has
 * always had. NumbersBench still pins it there.
 */
public class Numbers {

    private static final String[] ONES = {
            "zero", "one", "two", "three", "four", "five", "six", "seven",
            "eight", "nine", "ten", "eleven", "twelve", "thirteen",
            "fourteen", "fifteen", "sixteen", "seventeen", "eighteen",
            "nineteen"};

    private static final String[] TENS = {
            "", "", "twenty", "thirty", "forty", "fifty", "sixty",
            "seventy", "eighty", "ninety"};

    private interface Replacer {
        String replace(Matcher m);
    }

    private static String replaceAll(String text, Pattern p, Replacer r) {
        Matcher m = p.matcher(text);
        StringBuffer sb = new StringBuffer();
        while (m.find()) {
            m.appendReplacement(sb, Matcher.quoteReplacement(r.replace(m)));
        }
        m.appendTail(sb);
        return sb.toString();
    }

    private static final Pattern CURRENCY =
            Pattern.compile("\\$(\\d{1,3}(?:,\\d{3})+|\\d+)(?:\\.(\\d{1,2}))?");
    private static final Pattern PERCENT =
            Pattern.compile("(\\d[\\d,]*(?:\\.\\d+)?)%");
    private static final Pattern ORDINAL =
            Pattern.compile("\\b(\\d+)(?:st|nd|rd|th)\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern NUMBER =
            Pattern.compile("(?<![\\w])(\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)(?![\\w])");

    /** Expand every number in a spoken segment to words. */
    public static String expand(String text) {
        if (text == null) {
            return null;
        }
        text = replaceAll(text, CURRENCY, new Replacer() {
            @Override
            public String replace(Matcher m) {
                return currencyWords(m.group(1), m.group(2));
            }
        });
        text = replaceAll(text, PERCENT, new Replacer() {
            @Override
            public String replace(Matcher m) {
                return numberWords(m.group(1)) + " percent";
            }
        });
        text = replaceAll(text, ORDINAL, new Replacer() {
            @Override
            public String replace(Matcher m) {
                return ordinalWords(m.group(1));
            }
        });
        text = replaceAll(text, NUMBER, new Replacer() {
            @Override
            public String replace(Matcher m) {
                return numberWords(m.group(1));
            }
        });
        return text;
    }

    // ------------------------------------------------------------ shapes

    /** One number token: commas and at most one decimal point. */
    static String numberWords(String tok) {
        boolean hadCommas = tok.indexOf(',') >= 0;
        String clean = tok.replace(",", "");
        if (clean.length() > 15) {
            // an absurd digit string: read it digit by digit
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < clean.length(); i++) {
                char c = clean.charAt(i);
                if (Character.isDigit(c)) {
                    if (sb.length() > 0) {
                        sb.append(' ');
                    }
                    sb.append(ONES[c - '0']);
                }
            }
            return sb.toString();
        }
        int dot = clean.indexOf('.');
        if (dot >= 0) {
            String intPart = clean.substring(0, dot);
            String frac = clean.substring(dot + 1);
            long iv = intPart.isEmpty() ? 0 : Long.parseLong(intPart);
            StringBuilder sb = new StringBuilder(cardinal(iv)).append(" point");
            for (int i = 0; i < frac.length(); i++) {
                sb.append(' ').append(ONES[frac.charAt(i) - '0']);
            }
            return sb.toString();
        }
        long v = Long.parseLong(clean);
        if (!hadCommas && clean.length() == 4 && v >= 1000 && v <= 2099) {
            return yearWords((int) v);
        }
        return cardinal(v);
    }

    static String currencyWords(String dollarsTok, String centsTok) {
        long d = Long.parseLong(dollarsTok.replace(",", ""));
        int c = 0;
        if (centsTok != null) {
            c = Integer.parseInt(centsTok);
            if (centsTok.length() == 1) {
                c *= 10; // $50.5 is fifty dollars and fifty cents
            }
        }
        String dPart = cardinal(d) + (d == 1 ? " dollar" : " dollars");
        if (c == 0) {
            return dPart;
        }
        String cPart = cardinal(c) + (c == 1 ? " cent" : " cents");
        if (d == 0) {
            return cPart;
        }
        return dPart + " and " + cPart;
    }

    static String ordinalWords(String digits) {
        String phrase = cardinal(Long.parseLong(digits));
        int cut = Math.max(phrase.lastIndexOf(' '), phrase.lastIndexOf('-'));
        String head = cut >= 0 ? phrase.substring(0, cut + 1) : "";
        String last = cut >= 0 ? phrase.substring(cut + 1) : phrase;
        return head + ordinalWord(last);
    }

    private static String ordinalWord(String w) {
        if (w.equals("one")) {
            return "first";
        }
        if (w.equals("two")) {
            return "second";
        }
        if (w.equals("three")) {
            return "third";
        }
        if (w.equals("five")) {
            return "fifth";
        }
        if (w.equals("eight")) {
            return "eighth";
        }
        if (w.equals("nine")) {
            return "ninth";
        }
        if (w.equals("twelve")) {
            return "twelfth";
        }
        if (w.endsWith("y")) {
            return w.substring(0, w.length() - 1) + "ieth";
        }
        return w + "th";
    }

    // ------------------------------------------------------------ words

    static String cardinal(long v) {
        if (v == 0) {
            return "zero";
        }
        if (v < 0) {
            return "minus " + cardinal(-v);
        }
        StringBuilder sb = new StringBuilder();
        long[] scales = {1000000000L, 1000000L, 1000L};
        String[] names = {"billion", "million", "thousand"};
        long rest = v;
        for (int i = 0; i < scales.length; i++) {
            if (rest >= scales[i]) {
                if (sb.length() > 0) {
                    sb.append(' ');
                }
                sb.append(threeDigits((int) (rest / scales[i])))
                        .append(' ').append(names[i]);
                rest %= scales[i];
            }
        }
        if (rest > 0) {
            if (sb.length() > 0) {
                sb.append(' ');
            }
            sb.append(threeDigits((int) rest));
        }
        return sb.toString();
    }

    private static String threeDigits(int n) {
        StringBuilder sb = new StringBuilder();
        if (n >= 100) {
            sb.append(ONES[n / 100]).append(" hundred");
            n %= 100;
            if (n > 0) {
                sb.append(' ');
            }
        }
        if (n >= 20) {
            sb.append(TENS[n / 10]);
            if (n % 10 > 0) {
                sb.append('-').append(ONES[n % 10]);
            }
        } else if (n > 0) {
            sb.append(ONES[n]);
        }
        return sb.toString();
    }

    private static String twoDigit(int n) {
        if (n < 20) {
            return ONES[n];
        }
        return TENS[n / 10] + (n % 10 > 0 ? "-" + ONES[n % 10] : "");
    }

    static String yearWords(int y) {
        int hi = y / 100;
        int lo = y % 100;
        if (y >= 2000 && y <= 2009) {
            return "two thousand" + (lo > 0 ? " " + ONES[lo] : "");
        }
        if (y >= 2010) {
            return twoDigit(hi) + " " + twoDigit(lo);
        }
        if (y >= 1100) {
            if (lo == 0) {
                return ONES[hi] + " hundred";
            }
            if (lo < 10) {
                return ONES[hi] + " oh " + ONES[lo];
            }
            return ONES[hi] + " " + twoDigit(lo);
        }
        return cardinal(y); // 1000..1099 read as quantities
    }
}
