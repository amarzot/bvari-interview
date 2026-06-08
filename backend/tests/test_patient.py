from werkzeug.datastructures import ImmutableMultiDict, MultiDict

from api.patient import PatientIndexFilter


def test_patient_filter_from_args_empty():
    args: MultiDict[str, str] = ImmutableMultiDict()
    filter = PatientIndexFilter.from_args(args)

    assert filter.first_name == []
    assert filter.last_name == []
    assert filter.state == []
    assert filter.genes == []
    assert filter.diagnoses == []


def test_patient_filter_from_args():
    args: MultiDict[str, str] = ImmutableMultiDict(
        (
            ("first_name", "a b"),
            ("last_name", "c d"),
            ("state", "e f"),
            ("gene", "g h"),
            ("diagnosis", "i j"),
        )
    )
    filter = PatientIndexFilter.from_args(args)

    assert filter.first_name == ["a", "b"]
    assert filter.last_name == ["c", "d"]
    assert filter.state == ["e", "f"]
    assert filter.genes == ["g", "h"]
    assert filter.diagnoses == ["i", "j"]


def test_patient_filter_to_sql_empty():
    filter = PatientIndexFilter([], [], [], [], [])

    clause, values = filter.to_sql()
    assert clause == ""
    assert values == []


def test_patient_filter_to_sql():
    filter = PatientIndexFilter(
        first_name=["a", "b"],
        last_name=["c", "d"],
        state=["e", "f"],
        genes=["g", "h"],
        diagnoses=["i", "j"],
    )

    clause, values = filter.to_sql()
    assert clause == (
        "WHERE ((first_name LIKE ('%' || ? || '%'))"
        " OR (first_name LIKE ('%' || ? || '%')))"
        " AND ((last_name LIKE ('%' || ? || '%'))"
        " OR (last_name LIKE ('%' || ? || '%')))"
        " AND (state IN (?,?))"
        " AND ((EXISTS (SELECT 1 FROM json_each(genes) WHERE value LIKE ('%' || ? || '%')))"
        " OR (EXISTS (SELECT 1 FROM json_each(genes) WHERE value LIKE ('%' || ? || '%'))))"
        " AND ((EXISTS (SELECT 1 FROM json_each(diagnoses) WHERE value LIKE ('%' || ? || '%')))"
        " OR (EXISTS (SELECT 1 FROM json_each(diagnoses) WHERE value LIKE ('%' || ? || '%'))))"
    )
    assert values == ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]
