import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  ScrollView,
  TouchableOpacity,
  Image,
  ActivityIndicator,
  Alert,
  TextInput,
  StyleSheet,
} from 'react-native';
import * as ImagePicker from 'expo-image-picker';
import * as Location from 'expo-location';
import axios from 'axios';

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  scrollView: {
    padding: 20,
  },
  header: {
    alignItems: 'center',
    marginBottom: 30,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#333',
    marginBottom: 5,
  },
  subtitle: {
    fontSize: 14,
    color: '#666',
    textAlign: 'center',
  },
  section: {
    marginBottom: 25,
  },
  sectionTitle: {
    fontSize: 16,
    fontWeight: '600',
    color: '#333',
    marginBottom: 10,
  },
  inputContainer: {
    marginBottom: 15,
  },
  label: {
    fontSize: 14,
    fontWeight: '500',
    color: '#333',
    marginBottom: 5,
  },
  input: {
    backgroundColor: '#fff',
    borderRadius: 8,
    padding: 12,
    borderWidth: 1,
    borderColor: '#ddd',
    fontSize: 14,
  },
  buttonRow: {
    flexDirection: 'row',
    gap: 10,
    marginBottom: 15,
  },
  button: {
    flex: 1,
    backgroundColor: '#2196F3',
    padding: 12,
    borderRadius: 8,
    alignItems: 'center',
    justifyContent: 'center',
  },
  buttonText: {
    color: '#fff',
    fontWeight: '600',
    fontSize: 14,
  },
  imagePreview: {
    width: '100%',
    height: 250,
    borderRadius: 8,
    marginBottom: 15,
    backgroundColor: '#f0f0f0',
    justifyContent: 'center',
    alignItems: 'center',
  },
  locationBox: {
    backgroundColor: '#f0f0f0',
    padding: 12,
    borderRadius: 8,
    marginBottom: 15,
  },
  locationText: {
    fontSize: 14,
    color: '#666',
  },
  locationBtn: {
    backgroundColor: '#4CAF50',
    padding: 12,
    borderRadius: 8,
    alignItems: 'center',
    marginBottom: 15,
  },
  submitBtn: {
    backgroundColor: '#FF9800',
    padding: 14,
    borderRadius: 8,
    alignItems: 'center',
    marginBottom: 20,
  },
  submitBtnText: {
    color: '#fff',
    fontWeight: '700',
    fontSize: 16,
  },
  loading: {
    justifyContent: 'center',
    alignItems: 'center',
    padding: 20,
  },
  loadingText: {
    marginTop: 10,
    color: '#666',
  },
});

export default function FoundPersonApp() {
  const [name, setName] = useState('');
  const [contact, setContact] = useState('');
  const [image, setImage] = useState(null);
  const [location, setLocation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [serverIP, setServerIP] = useState('192.168.0.50'); // CHANGE THIS TO YOUR IP

  useEffect(() => {
    requestPermissions();
  }, []);

  const requestPermissions = async () => {
    const { status: cameraStatus } = await ImagePicker.requestCameraPermissionsAsync();
    const { status: libraryStatus } = await ImagePicker.requestMediaLibraryPermissionsAsync();
    const { status: locationStatus } = await Location.requestForegroundPermissionsAsync();

    if (cameraStatus !== 'granted' || libraryStatus !== 'granted' || locationStatus !== 'granted') {
      Alert.alert('Permissions Required', 'Please grant camera, library, and location permissions');
    }
  };

  const pickImage = async () => {
    try {
      const result = await ImagePicker.launchImageLibraryAsync({
        mediaTypes: ['images'],
        allowsEditing: true,
        aspect: [4, 3],
        quality: 1,
      });

      if (!result.canceled) {
        setImage(result.assets[0]);
      }
    } catch (error) {
      Alert.alert('Error', 'Failed to pick image');
    }
  };

  const takePhoto = async () => {
    try {
      const result = await ImagePicker.launchCameraAsync({
        allowsEditing: true,
        aspect: [4, 3],
        quality: 1,
      });

      if (!result.canceled) {
        setImage(result.assets[0]);
      }
    } catch (error) {
      Alert.alert('Error', 'Failed to take photo');
    }
  };

  const getLocation = async () => {
    try {
      setLoading(true);
      const currentLocation = await Location.getCurrentPositionAsync({});
      setLocation(currentLocation.coords);
      setLoading(false);
      Alert.alert('Success', 'Location updated');
    } catch (error) {
      setLoading(false);
      Alert.alert('Error', 'Failed to get location');
    }
  };

  const uploadFoundPerson = async () => {
    if (!name.trim()) {
      Alert.alert('Error', 'Please enter your name');
      return;
    }
    if (!contact.trim()) {
      Alert.alert('Error', 'Please enter your contact');
      return;
    }
    if (!image) {
      Alert.alert('Error', 'Please select a photo');
      return;
    }
    if (!location) {
      Alert.alert('Error', 'Please get current location');
      return;
    }

    try {
      setLoading(true);

      const formData = new FormData();
      formData.append('image', {
        uri: image.uri,
        type: 'image/jpeg',
        name: 'found_person.jpg',
      });
      formData.append('lat', location.latitude.toString());
      formData.append('lon', location.longitude.toString());
      formData.append('reporter_name', name);
      formData.append('reporter_contact', contact);

      const response = await axios.post(
        `http://${serverIP}:5000/api/report-found`,
        formData,
        {
          headers: {
            'Content-Type': 'multipart/form-data',
          },
          timeout: 30000,
        }
      );

      setLoading(false);

      if (response.data.success) {
        const matchCount = response.data.matches_found || 0;
        Alert.alert(
          '✅ Success!',
          `Report submitted!\n\n${matchCount} match(es) found!\n\nMatches printed to server terminal.\n\nContact: ${contact}`
        );
        
        // Reset form
        setName('');
        setContact('');
        setImage(null);
        setLocation(null);
      } else {
        Alert.alert('Error', response.data.error || 'Upload failed');
      }
    } catch (error) {
      setLoading(false);
      console.error('Upload error:', error);
      Alert.alert(
        'Error',
        `Failed to upload: ${error.message}\n\nMake sure:\n1. Flask server is running\n2. Correct IP in the app\n3. Both on same network`
      );
    }
  };

  return (
    <View style={styles.container}>
      <ScrollView style={styles.scrollView}>
        {/* Header */}
        <View style={styles.header}>
          <Text style={styles.title}>Found Person Report</Text>
          <Text style={styles.subtitle}>Help reunite missing people with their families</Text>
        </View>

        {/* Photo Section */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>📷 Photo *</Text>
          
          {image ? (
            <Image
              source={{ uri: image.uri }}
              style={styles.imagePreview}
            />
          ) : (
            <View style={[styles.imagePreview, { backgroundColor: '#f0f0f0' }]}>
              <Text style={{ color: '#999' }}>No image selected</Text>
            </View>
          )}

          <View style={styles.buttonRow}>
            <TouchableOpacity
              style={styles.button}
              onPress={takePhoto}
              disabled={loading}
            >
              <Text style={styles.buttonText}>📷 Camera</Text>
            </TouchableOpacity>
            <TouchableOpacity
              style={styles.button}
              onPress={pickImage}
              disabled={loading}
            >
              <Text style={styles.buttonText}>📁 Pick Photo</Text>
            </TouchableOpacity>
          </View>
        </View>

        {/* Location Section */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>📍 Location *</Text>
          
          {location ? (
            <View style={styles.locationBox}>
              <Text style={styles.locationText}>
                📍 Latitude: {location.latitude.toFixed(4)}
              </Text>
              <Text style={styles.locationText}>
                📍 Longitude: {location.longitude.toFixed(4)}
              </Text>
            </View>
          ) : (
            <View style={styles.locationBox}>
              <Text style={styles.locationText}>📍 Location not set</Text>
            </View>
          )}

          <TouchableOpacity
            style={styles.locationBtn}
            onPress={getLocation}
            disabled={loading}
          >
            {loading ? (
              <ActivityIndicator color="#fff" />
            ) : (
              <Text style={styles.buttonText}>📍 Get Current Location</Text>
            )}
          </TouchableOpacity>
        </View>

        {/* Form Section */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>👤 Your Information</Text>

          <View style={styles.inputContainer}>
            <Text style={styles.label}>Your Name *</Text>
            <TextInput
              style={styles.input}
              placeholder="Enter your name"
              value={name}
              onChangeText={setName}
              editable={!loading}
            />
          </View>

          <View style={styles.inputContainer}>
            <Text style={styles.label}>Contact (Email/Phone) *</Text>
            <TextInput
              style={styles.input}
              placeholder="Enter contact info"
              value={contact}
              onChangeText={setContact}
              editable={!loading}
            />
          </View>
        </View>

        {/* Loading */}
        {loading && (
          <View style={styles.loading}>
            <ActivityIndicator size="large" color="#2196F3" />
            <Text style={styles.loadingText}>Processing...</Text>
          </View>
        )}

        {/* Submit Button */}
        <TouchableOpacity
          style={styles.submitBtn}
          onPress={uploadFoundPerson}
          disabled={loading}
        >
          <Text style={styles.submitBtnText}>✅ Report Found Person</Text>
        </TouchableOpacity>

        {/* Info Box */}
        <View style={{ backgroundColor: '#f0f0f0', padding: 12, borderRadius: 8, marginBottom: 20 }}>
          <Text style={{ fontWeight: '600', marginBottom: 5 }}>ℹ️ Server Configuration</Text>
          <Text style={{ color: '#666', fontSize: 12, marginBottom: 5 }}>
            Current Server IP: {serverIP}:5000
          </Text>
          <Text style={{ color: '#666', fontSize: 12 }}>
            To change, edit serverIP variable in App.js
          </Text>
        </View>
      </ScrollView>
    </View>
  );
}
