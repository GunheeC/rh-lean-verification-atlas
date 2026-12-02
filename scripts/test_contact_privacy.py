"""Regression checks for exact publication consent and the Git author identity."""
from collections import Counter
import gzip
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from scan_privacy import GZIP_FAILURE, PUBLIC_EMAILS, archive_name_hits, count_tokens
from scan_public_history import OWNER, matches


class PublicContactTests(unittest.TestCase):
    def test_json_escaped_line_ending_and_real_contact(self):
        explicit = "@" + "ZMod.LFunction"
        no_contact = json.dumps({"stdout": "type follows\n" + explicit}).encode()
        self.assertFalse(count_tokens(no_contact))
        literal = json.dumps({"stdout": "literal " + "\\n" + explicit}).encode()
        self.assertEqual(count_tokens(literal)["email_candidate"], 1)
        # Decode real escaped addresses too, including in a repeated JSON key.
        address = b"reader" + b"\\u0040" + b"domain.edu"
        repeated = b'{"id":"' + address + b'","id":"duplicate"}'
        self.assertEqual(count_tokens(repeated)["email_candidate"], 1)

    def test_known_contacts_and_boundaries(self):
        contacts = {
            b"GunheeC" + b"@users.noreply.github.com": "authorized_owner_noreply",
            b"wvx17" + b"@txstate.edu": "authorized_academic_email",
            b"geonhee" + b"@transcendq.com": "authorized_company_email",
        }
        self.assertEqual(contacts, PUBLIC_EMAILS)
        for address, category in contacts.items():
            for wrapper in (b"%s.", b"<%s>", b"mailto:%s", b"`%s`", b"'%s'"):
                with self.subTest(category=category, wrapper=wrapper):
                    self.assertEqual(count_tokens(wrapper % address), Counter({category: 1}))
            local, domain = address.split(b"@")
            other = (
                address.upper(), local + b"+mail@" + domain, b"other." + address,
                local + b"@sub." + domain, address + b".org", b"other!" + address,
                "é".encode() + address, address + "é".encode(), b"another@" + domain,
                local + b"@" + "tхstate.edu".encode(), address + "。example".encode(),
                "상대".encode() + b"@" + "수학.한국".encode(),
            )
            for candidate in other:
                with self.subTest(category=category, case=candidate):
                    self.assertEqual(count_tokens(candidate), Counter(email_candidate=1))
        self.assertEqual(OWNER, b"Gunhee Cho <GunheeC" + b"@users.noreply.github.com>")

    def test_single_gzip_member_uses_every_plaintext_rule(self):
        secret = b"-----BEGIN " + b"PRIVATE KEY-----"
        contact = b"person" + b"@" + b"domain.edu"
        location = b"/" + b"home/" + b"example_account"
        host = b"sample" + b".internal"
        addr = b"192." + b"168.2.5"
        prompt = b"[" + b"assistant]"
        for plain, category in ((contact, "email_candidate"), (secret, "private_key"),
                                (location, "absolute_local_path"), (host, "host_candidate"),
                                (addr, "private_network_address"), (prompt, "transcript_marker")):
            with self.subTest(category=category):
                member = gzip.compress(plain, mtime=0)
                self.assertEqual(matches(member), matches(plain))
                self.assertGreater(matches(member)[category], 0)
                self.assertEqual(count_tokens(member), count_tokens(plain))
        self.assertFalse(matches(gzip.compress(b"1234\t5678\n", mtime=0)))

    def test_gzip_unexamined_data_fails_closed(self):
        member = gzip.compress(b"reader-visible text", mtime=0)
        flagged = Counter({GZIP_FAILURE: 1})
        self.assertEqual(archive_name_hits("packed.GZ", False), flagged)
        self.assertFalse(archive_name_hits("packed.gz", True))
        broken_crc = member[:-8] + bytes((member[-8] ^ 1,)) + member[-7:]
        decorated = [member[:3] + bytes((bit,)) + member[4:] for bit in (1, 2, 4, 8, 16, 32)]
        for blob in [member[:2], member[:-1], broken_crc, member + b"trailing",
                     member + member, gzip.compress(member, mtime=0),
                     gzip.compress(b"binary\0wrapper", mtime=0), gzip.compress(b"\xfftext", mtime=0), *decorated]:
            self.assertEqual(matches(blob), flagged)
            self.assertEqual(count_tokens(blob), flagged)
        with patch("scan_privacy.GZIP_LIMIT", len(b"reader-visible text") - 1):
            self.assertEqual(matches(member), flagged)
        with patch("scan_privacy.GZIP_LIMIT", len(b"reader-visible text")):
            self.assertFalse(matches(member))

    def test_scanner_sources_introduce_no_candidates(self):
        for name in ("scan_privacy.py", "scan_public_history.py", Path(__file__).name):
            self.assertFalse(count_tokens(Path(__file__).with_name(name).read_bytes()))


if __name__ == "__main__":
    unittest.main()
