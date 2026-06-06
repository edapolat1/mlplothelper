class RecursiveConfigParser:
    """
    Parses nested plot configuration dictionaries using recursion.
    """

    @staticmethod
    def flatten(config, parent_key=""):
        """
        Flattens a nested dictionary.

        Example:
        {"title": {"font": {"size": 14}}}

        becomes:

        {"title.font.size": 14}
        """

        flattened_config = {}

        for key, value in config.items():

            # Create new key name
            if parent_key == "":
                new_key = key
            else:
                new_key = parent_key + "." + key

            # If value is dictionary, call the function again
            if isinstance(value, dict):

                nested_result = RecursiveConfigParser.flatten(
                    value,
                    new_key
                )

                flattened_config.update(nested_result)

            else:

                flattened_config[new_key] = value

        return flattened_config
