# Contributing to AI HQ Skills

[English overview](README.md) · [По-русски](README.ru.md)

English and Russian contributions are welcome. Small, reproducible cases help the most.

## Report a problem

Use the [case template](https://github.com/BlackWizlock/hq-migrate-skill/issues/new?template=skill-feedback.md). Include the host, skill, smallest fictional input and the actual and expected decisions. Give a nearby case where the opposite decision is correct. For a translation, name the section and language.

Do not paste real prompts, credentials, private paths, exports or customer documents. For sensitive issues, use GitHub's private vulnerability reporting if enabled. Otherwise ask the maintainer for a private channel without disclosing details.

## Send a patch

1. Work on a branch in your fork. Keep existing skill folder names and raw links stable.
2. Start from a case that fails. Change one behavior at a time. Preserve user approval, project boundaries and the ability to work without private integrations.
3. Keep `SKILL.md` usable as plain text. Explain optional tools and the fallback when they are missing. Test with a clean conversation, a missing input and a counterexample.
4. For checker changes run `python3 -B -m unittest discover -s tests -v` from the repository root. Only the Python standard library is needed.
5. Check both READMEs and relative links. Include tested hosts, limitations and synthetic results in your pull request. Mention any new access to files, networks or persistent state.

Contributions are under the [MIT license](LICENSE). Submit only work you have permission to share.

## Для участников

Можно писать по-русски. Для замечания достаточно назвать навык и среду, дать вымышленный вход, ожидаемое и фактическое решение. Добавьте пример, где предлагаемое правило не должно сработать. Перед отправкой правки проверьте новый чат, случай с неполными данными и обе версии README. Не публикуйте исходные переписки, ключи, частные пути и документы клиентов. Для чувствительной проблемы запросите закрытый канал без описания деталей.
