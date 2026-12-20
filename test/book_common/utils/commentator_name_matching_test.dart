import 'package:flutter_test/flutter_test.dart';
import 'package:otzaria/book_common/utils/commentator_name_matching.dart';

void main() {
  group(
    'findMatchingCommentator with a stray link from another book (#7255)',
    () {
      const shabbatCommentators = [
        'גליון הש"ס על שבת',
        'רש"י על בבא קמא',
        'רש"י על שבת',
        'תוספות על בבא בתרא',
        'תוספות על שבת',
      ];

      test('a category base name picks the commentary on the open book', () {
        expect(
          findMatchingCommentator(
            'רש"י',
            shabbatCommentators,
            commentedBookTitle: 'שבת',
          ),
          'רש"י על שבת',
        );
        expect(
          findMatchingCommentator(
            'תוספות',
            shabbatCommentators,
            commentedBookTitle: 'שבת',
          ),
          'תוספות על שבת',
        );
      });

      test('the choice does not depend on the order of the list', () {
        expect(
          findMatchingCommentator(
            'רש"י',
            shabbatCommentators.reversed.toList(),
            commentedBookTitle: 'שבת',
          ),
          'רש"י על שבת',
        );
      });

      test('the entire title after על must match the open book', () {
        const expected = 'ביאור על שבת';
        const candidates = [
          'ביאור על משנה שבת',
          'ביאור על פירוש על שבת',
          expected,
        ];

        for (final available in [candidates, candidates.reversed.toList()]) {
          expect(
            findMatchingCommentator(
              'ביאור',
              available,
              commentedBookTitle: 'שבת',
            ),
            expected,
          );
        }
      });

      test('commentary titles without על can match the open book', () {
        expect(
          findMatchingCommentator('ביאור', const [
            'ביאור על משנה שבת',
            'ביאור שבת',
          ], commentedBookTitle: 'שבת'),
          'ביאור שבת',
        );
      });

      test(
        'without a commentary on the open book the first base match stays',
        () {
          expect(
            findMatchingCommentator('רש"י', const [
              'רש"י על בבא קמא',
            ], commentedBookTitle: 'שבת'),
            'רש"י על בבא קמא',
          );
        },
      );
    },
  );

  group('findMatchingCommentator without a commented book', () {
    test('a missing name matches nothing', () {
      expect(findMatchingCommentator(null, const ['רש"י על בראשית']), isNull);
    });

    test('an exact match wins over a longer name', () {
      expect(
        findMatchingCommentator('רש"י', const ['רש"י על בראשית', 'רש"י']),
        'רש"י',
      );
    });

    test('a prefix match wins over a containing name', () {
      expect(
        findMatchingCommentator('אבן עזרא', const [
          'פירוש אבן עזרא',
          'אבן עזרא על בראשית',
        ]),
        'אבן עזרא על בראשית',
      );
    });

    test('a containing name is matched', () {
      expect(
        findMatchingCommentator('אבן עזרא', const ['פירוש אבן עזרא']),
        'פירוש אבן עזרא',
      );
    });

    test('a name that contains an available one is matched last', () {
      expect(
        findMatchingCommentator('רמב"ן על בראשית', const ['רמב"ן']),
        'רמב"ן',
      );
    });

    test('a name with no match returns null', () {
      expect(findMatchingCommentator('ספורנו', const ['רש"י']), isNull);
    });
  });

  group('carryCommentatorsToBook', () {
    const available = ['רש"י על שמואל ב', 'רד"ק על שמואל ב'];

    test('a commentator of the previous part goes to the same family', () {
      expect(
        carryCommentatorsToBook(
          const ['רש"י על שמואל א', 'רד"ק על שמואל א'],
          available,
          'שמואל ב',
        ),
        available,
      );
    });

    test('an available title is kept as it is', () {
      expect(
        carryCommentatorsToBook(
          const ['רד"ק על שמואל ב'],
          available,
          'שמואל ב',
        ),
        const ['רד"ק על שמואל ב'],
      );
    });

    test('no match, or more than one, keeps the title as it is', () {
      expect(
        carryCommentatorsToBook(
          const ['מלבי"ם על שמואל א', 'מצודת דוד על שמואל א'],
          const [
            'רש"י על שמואל ב',
            'מצודת דוד על שמואל ב',
            'מצודת דוד שמואל ב',
          ],
          'שמואל ב',
        ),
        const ['מלבי"ם על שמואל א', 'מצודת דוד על שמואל א'],
      );
    });

    test('two titles that meet on one commentator appear once', () {
      expect(
        carryCommentatorsToBook(
          const ['רש"י על שמואל א', 'רש"י על שמואל ב'],
          available,
          'שמואל ב',
        ),
        const ['רש"י על שמואל ב'],
      );
    });
  });
}
