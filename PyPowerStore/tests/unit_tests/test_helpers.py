"""Unit Tests for Helpers"""

from unittest.mock import MagicMock

import pytest

from PyPowerStore.utils import helpers



class TestHelpers:
    """
    Unit tests for helpers module
    """

    def test_set_provisioning_obj(self):
        """
        Test set_provisioning_obj
        """
        mock_provisioning = MagicMock()
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.PROVISIONING_OBJ == mock_provisioning

    def test_prepare_querystring_with_dicts(self):
        """
        Test prepare_querystring with dict arguments
        """
        dict1 = {"select": "id,name"}
        dict2 = {"limit": 100}
        result = helpers.prepare_querystring(dict1, dict2, offset=0)
        assert result == {"select": "id,name", "limit": 100, "offset": 0}

    def test_prepare_querystring_with_non_dict(self):
        """
        Test prepare_querystring with non-dict arguments
        """
        result = helpers.prepare_querystring("not_a_dict", {"select": "id"})
        assert result == {"select": "id"}

    def test_get_logger_disabled(self):
        """
        Test get_logger with logging disabled
        """
        logger = helpers.get_logger("test_module", enable_log=False)
        assert logger.disabled is True

    def test_get_logger_enabled(self):
        """
        Test get_logger with logging enabled
        """
        logger = helpers.get_logger("test_module", enable_log=True)
        assert logger.disabled is False

    def test_is_foot_hill_or_higher_true(self):
        """
        Test is_foot_hill_or_higher returns True for version 2.0.0.0 or higher
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "2.0.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_foot_hill_or_higher() is True

    def test_is_foot_hill_or_higher_false(self):
        """
        Test is_foot_hill_or_higher returns False for version below 2.0.0.0
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "1.0.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_foot_hill_or_higher() is False

    def test_is_foot_hill_or_higher_none(self):
        """
        Test is_foot_hill_or_higher returns False when version is None
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = None
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_foot_hill_or_higher() is False

    def test_is_malka_or_higher_true(self):
        """
        Test is_malka_or_higher returns True for version 3.2.0.0 or higher
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "3.2.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_malka_or_higher() is True

    def test_is_malka_or_higher_false(self):
        """
        Test is_malka_or_higher returns False for version below 2.1.0.0
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "2.0.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_malka_or_higher() is False

    def test_is_malka_or_higher_none(self):
        """
        Test is_malka_or_higher returns False when version is None
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = None
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_malka_or_higher() is False

    def test_is_foot_hill_prime_or_higher_true(self):
        """
        Test is_foot_hill_prime_or_higher returns True for version 3.0.0.0 or higher
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "3.0.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_foot_hill_prime_or_higher() is True

    def test_is_foot_hill_prime_or_higher_false(self):
        """
        Test is_foot_hill_prime_or_higher returns False for version below 3.0.0.0
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "2.5.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_foot_hill_prime_or_higher() is False

    def test_is_foot_hill_prime_or_higher_none(self):
        """
        Test is_foot_hill_prime_or_higher returns False when version is None
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = None
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_foot_hill_prime_or_higher() is False

    def test_is_victory_or_higher_true(self):
        """
        Test is_victory_or_higher returns True for version 4.0.0.0 or higher
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "4.0.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_victory_or_higher() is True

    def test_is_victory_or_higher_false(self):
        """
        Test is_victory_or_higher returns False for version below 4.0.0.0
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = "3.5.0.0"
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_victory_or_higher() is False

    def test_is_victory_or_higher_none(self):
        """
        Test is_victory_or_higher returns False when version is None
        """
        mock_provisioning = MagicMock()
        mock_provisioning.get_array_version.return_value = None
        helpers.set_provisioning_obj(mock_provisioning)
        assert helpers.is_victory_or_higher() is False

    def test_filtered_details_with_eq_operator(self):
        """
        Test filtered_details with eq operator
        """
        filterable_keys = ["name", "id"]
        filter_dict = {"name": "eq.test_volume"}
        resource_list = [
            {"id": "1", "name": "test_volume"},
            {"id": "2", "name": "other_volume"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_filtered_details_with_neq_operator(self):
        """
        Test filtered_details with neq operator
        """
        filterable_keys = ["name", "id"]
        filter_dict = {"name": "neq.test_volume"}
        resource_list = [
            {"id": "1", "name": "test_volume"},
            {"id": "2", "name": "other_volume"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "2"

    def test_filtered_details_with_ilike_operator_contains(self):
        """
        Test filtered_details with ilike operator for contains
        """
        filterable_keys = ["name"]
        filter_dict = {"name": "ilike.*test*"}
        resource_list = [
            {"id": "1", "name": "my_test_volume"},
            {"id": "2", "name": "other_volume"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_filtered_details_with_ilike_operator_startswith(self):
        """
        Test filtered_details with ilike operator for startswith
        """
        filterable_keys = ["name"]
        filter_dict = {"name": "ilike.test"}
        resource_list = [
            {"id": "1", "name": "test_volume"},
            {"id": "2", "name": "other_test"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_filtered_details_with_ilike_operator_endswith(self):
        """
        Test filtered_details with ilike operator for endswith
        """
        filterable_keys = ["name"]
        filter_dict = {"name": "ilike.*volume"}
        resource_list = [
            {"id": "1", "name": "test_volume"},
            {"id": "2", "name": "other_test"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_filtered_details_with_ilike_operator_invalid_type(self):
        """
        Test filtered_details with ilike operator on non-string type
        """
        filterable_keys = ["size"]
        filter_dict = {"size": "ilike.*100*"}
        resource_list = [
            {"id": "1", "name": "test_volume", "size": 100},
        ]
        with pytest.raises(TypeError) as exc_info:
            helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert "string type" in str(exc_info.value)

    def test_filtered_details_with_gt_operator_int(self):
        """
        Test filtered_details with gt operator for int
        """
        filterable_keys = ["size"]
        filter_dict = {"size": "gt.100"}
        resource_list = [
            {"id": "1", "name": "test_volume", "size": 200},
            {"id": "2", "name": "other_volume", "size": 50},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_filtered_details_with_gt_operator_float(self):
        """
        Test filtered_details with gt operator for float
        """
        filterable_keys = ["size"]
        filter_dict = {"size": "gt.100.5"}
        resource_list = [
            {"id": "1", "name": "test_volume", "size": 200.5},
            {"id": "2", "name": "other_volume", "size": 50.5},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_filtered_details_with_gt_operator_invalid_type(self):
        """
        Test filtered_details with gt operator on non-int type
        """
        filterable_keys = ["name"]
        filter_dict = {"name": "gt.100"}
        resource_list = [
            {"id": "1", "name": "test_volume"},
        ]
        with pytest.raises(TypeError) as exc_info:
            helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert "int type" in str(exc_info.value)

    def test_filtered_details_with_lt_operator_int(self):
        """
        Test filtered_details with lt operator for int
        """
        filterable_keys = ["size"]
        filter_dict = {"size": "lt.100"}
        resource_list = [
            {"id": "1", "name": "test_volume", "size": 200},
            {"id": "2", "name": "other_volume", "size": 50},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "2"

    def test_filtered_details_with_lt_operator_float(self):
        """
        Test filtered_details with lt operator for float
        """
        filterable_keys = ["size"]
        filter_dict = {"size": "lt.100.5"}
        resource_list = [
            {"id": "1", "name": "test_volume", "size": 200.5},
            {"id": "2", "name": "other_volume", "size": 50.5},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "2"

    def test_filtered_details_with_lt_operator_invalid_type(self):
        """
        Test filtered_details with lt operator on non-int type
        """
        filterable_keys = ["name"]
        filter_dict = {"name": "lt.100"}
        resource_list = [
            {"id": "1", "name": "test_volume"},
        ]
        with pytest.raises(TypeError) as exc_info:
            helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert "int type" in str(exc_info.value)

    def test_filtered_details_with_invalid_key(self):
        """
        Test filtered_details with invalid filterable key
        """
        filterable_keys = ["name"]
        filter_dict = {"invalid_key": "eq.test"}
        resource_list = [
            {"id": "1", "name": "test_volume"},
        ]
        with pytest.raises(KeyError) as exc_info:
            helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert "not supported for filtering" in str(exc_info.value)

    def test_filtered_details_for_chap_config(self):
        """
        Test filtered_details for CHAP config (no name field)
        """
        filterable_keys = ["id"]
        filter_dict = {"id": "eq.1"}
        resource_list = [
            {"id": "1", "mode": "Single"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "CHAP config")
        assert len(result) == 1
        assert "name" not in result[0]

    def test_filtered_details_for_service_config(self):
        """
        Test filtered_details for service config (no name field)
        """
        filterable_keys = ["id"]
        filter_dict = {"id": "eq.1"}
        resource_list = [
            {"id": "1", "is_ssh_enabled": True},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "service config")
        assert len(result) == 1
        assert "name" not in result[0]

    def test_filtered_details_for_security_config(self):
        """
        Test filtered_details for security config (no name field)
        """
        filterable_keys = ["id"]
        filter_dict = {"id": "eq.1"}
        resource_list = [
            {"id": "1", "protocol_mode": "TLSv1_2"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "security config")
        assert len(result) == 1
        assert "name" not in result[0]

    def test_filtered_details_for_remote_support_contact(self):
        """
        Test filtered_details for remote_support_contact (no name field)
        """
        filterable_keys = ["id"]
        filter_dict = {"id": "eq.1"}
        resource_list = [
            {"id": "1", "email": "test@example.com"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "remote_support_contact")
        assert len(result) == 1
        assert "name" not in result[0]

    def test_filtered_details_for_ldap_domain(self):
        """
        Test filtered_details for ldap_domain (no name field)
        """
        filterable_keys = ["id"]
        filter_dict = {"id": "eq.1"}
        resource_list = [
            {"id": "1", "domain_name": "example.com"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "ldap_domain")
        assert len(result) == 1
        assert "name" not in result[0]

    def test_filtered_details_for_discovered_appliances(self):
        """
        Test filtered_details for discovered_appliances (includes all fields)
        """
        filterable_keys = ["id"]
        filter_dict = {"id": "eq.1"}
        resource_list = [
            {"id": "1", "link_local_address": "169.254.1.1", "service_tag": "ABC123"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "discovered_appliances")
        assert len(result) == 1
        assert result[0]["link_local_address"] == "169.254.1.1"
        assert result[0]["service_tag"] == "ABC123"

    def test_filtered_details_with_multiple_filters(self):
        """
        Test filtered_details with multiple filter conditions
        """
        filterable_keys = ["name", "size"]
        filter_dict = {"name": "eq.test_volume", "size": "gt.100"}
        resource_list = [
            {"id": "1", "name": "test_volume", "size": 200},
            {"id": "2", "name": "test_volume", "size": 50},
            {"id": "3", "name": "other_volume", "size": 200},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_filtered_details_with_dots_in_value(self):
        """
        Test filtered_details with dots in the filter value
        """
        filterable_keys = ["name"]
        filter_dict = {"name": "eq.test.volume.name"}
        resource_list = [
            {"id": "1", "name": "test.volume.name"},
            {"id": "2", "name": "other_volume"},
        ]
        result = helpers.filtered_details(filterable_keys, filter_dict, resource_list, "volume")
        assert len(result) == 1
        assert result[0]["id"] == "1"

    def test_apply_operators_with_eq(self):
        """
        Test apply_operators with eq operator
        """
        filter_dict = {"name": "eq.test"}
        resource = {"id": "1", "name": "test"}
        count = helpers.apply_operators(filter_dict, "name", resource, 0)
        assert count == 1

    def test_apply_operators_with_neq(self):
        """
        Test apply_operators with neq operator
        """
        filter_dict = {"name": "neq.test"}
        resource = {"id": "1", "name": "other"}
        count = helpers.apply_operators(filter_dict, "name", resource, 0)
        assert count == 1
