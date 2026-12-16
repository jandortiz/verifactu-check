from dataclasses import FrozenInstanceError

import pytest

from verifactu_check.profiles import PROFILE_0_1_2


def test_profile_can_not_change():
    with pytest.raises(FrozenInstanceError):
        PROFILE_0_1_2.version = "0.1.3"


def test_profile_fields_as_tuples():
    assert isinstance(PROFILE_0_1_2.registration_fields, tuple)
    assert isinstance(PROFILE_0_1_2.cancellation_fields, tuple)
