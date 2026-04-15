import React from 'react';
import { View, Text, Button } from 'react-native';

const HomeScreen = () => {
  const handlePress = () => {
    // Handle button press
  };

  return (
    <View>
      <Text>Welcome to the Home Screen!</Text>
      <Button title="Press Me" onPress={handlePress} />
    </View>
  );
};

export default HomeScreen;